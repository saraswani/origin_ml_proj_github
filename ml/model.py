"""
GitScore Random Forest Regressor Implementation.
Provides a pure NumPy implementation of Random Forest Regression with
Variance Reduction (MSE) splitting, bootstrap bagging, feature subspace sampling,
and feature importance calculations.
"""

import pickle
import numpy as np


class DecisionTreeNode:
    def __init__(
        self,
        feature_index=None,
        threshold=None,
        left=None,
        right=None,
        value=None,
        mse_reduction=0.0
    ):
        self.feature_index = feature_index
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value
        self.mse_reduction = mse_reduction

    @property
    def is_leaf(self):
        return self.value is not None


class DecisionTreeRegressor:
    def __init__(
        self,
        max_depth=12,
        min_samples_split=4,
        min_samples_leaf=2,
        max_features=None,
        random_state=None
    ):
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.max_features = max_features
        self.random_state = random_state
        self.root = None
        self.feature_importances_ = None
        self.n_features_ = None
        self.rng = np.random.RandomState(random_state)

    def _calculate_mse(self, y):
        if len(y) == 0:
            return 0.0
        mean = np.mean(y)
        return float(np.mean((y - mean) ** 2))

    def _best_split(self, X, y, feature_indices):
        best_gain = -1.0
        best_feat = None
        best_thresh = None
        n_samples = len(y)
        
        current_mse = self._calculate_mse(y)
        if current_mse == 0.0:
            return None, None, 0.0

        for feat in feature_indices:
            col_values = X[:, feat]
            unique_vals = np.unique(col_values)
            if len(unique_vals) <= 1:
                continue

            # Check candidate thresholds (up to 15 quantiles for speed & quality)
            if len(unique_vals) > 15:
                thresholds = np.percentile(unique_vals, np.linspace(10, 90, 9))
            else:
                thresholds = (unique_vals[:-1] + unique_vals[1:]) / 2.0

            for thresh in thresholds:
                left_mask = col_values <= thresh
                right_mask = ~left_mask
                
                n_left = np.sum(left_mask)
                n_right = n_samples - n_left

                if n_left < self.min_samples_leaf or n_right < self.min_samples_leaf:
                    continue

                mse_left = self._calculate_mse(y[left_mask])
                mse_right = self._calculate_mse(y[right_mask])

                weighted_child_mse = (n_left / n_samples) * mse_left + (n_right / n_samples) * mse_right
                gain = current_mse - weighted_child_mse

                if gain > best_gain:
                    best_gain = gain
                    best_feat = feat
                    best_thresh = thresh

        return best_feat, best_thresh, max(0.0, best_gain)

    def _build_tree(self, X, y, depth=0):
        n_samples, n_features = X.shape

        # Leaf conditions
        if (
            depth >= self.max_depth
            or n_samples < self.min_samples_split
            or np.all(y == y[0])
        ):
            return DecisionTreeNode(value=float(np.mean(y)))

        # Subspace feature selection
        if isinstance(self.max_features, str) and self.max_features == "sqrt":
            n_sub = max(1, int(np.sqrt(n_features)))
        elif isinstance(self.max_features, int):
            n_sub = min(n_features, self.max_features)
        else:
            n_sub = n_features

        feature_indices = self.rng.choice(n_features, size=n_sub, replace=False)
        feat, thresh, gain = self._best_split(X, y, feature_indices)

        if feat is None or gain <= 1e-7:
            return DecisionTreeNode(value=float(np.mean(y)))

        # Accumulate feature importance (variance reduction * sample proportion)
        self.feature_importances_[feat] += gain * (n_samples / self._total_samples)

        left_mask = X[:, feat] <= thresh
        right_mask = ~left_mask

        left_child = self._build_tree(X[left_mask], y[left_mask], depth + 1)
        right_child = self._build_tree(X[right_mask], y[right_mask], depth + 1)

        return DecisionTreeNode(
            feature_index=feat,
            threshold=thresh,
            left=left_child,
            right=right_child,
            mse_reduction=gain
        )

    def fit(self, X, y):
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y, dtype=np.float64)
        self.n_features_ = X.shape[1]
        self._total_samples = len(y)
        self.feature_importances_ = np.zeros(self.n_features_, dtype=np.float64)

        self.root = self._build_tree(X, y, depth=0)
        return self

    def _predict_row(self, node, x):
        if node.is_leaf:
            return node.value
        if x[node.feature_index] <= node.threshold:
            return self._predict_row(node.left, x)
        return self._predict_row(node.right, x)

    def predict(self, X):
        X = np.asarray(X, dtype=np.float64)
        return np.array([self._predict_row(self.root, row) for row in X])


class RandomForestRegressor:
    """
    Random Forest Regressor implemented in pure NumPy for high portability and zero C-extension issues.
    """
    def __init__(
        self,
        n_estimators=100,
        max_depth=12,
        min_samples_split=4,
        min_samples_leaf=2,
        max_features="sqrt",
        random_state=42
    ):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.max_features = max_features
        self.random_state = random_state
        self.trees = []
        self.feature_importances_ = None

    def fit(self, X, y):
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y, dtype=np.float64)
        n_samples, n_features = X.shape
        rng = np.random.RandomState(self.random_state)

        self.trees = []
        total_importances = np.zeros(n_features, dtype=np.float64)

        for i in range(self.n_estimators):
            tree_seed = rng.randint(0, 1000000)
            tree_rng = np.random.RandomState(tree_seed)
            # Bootstrap sample
            boot_idx = tree_rng.choice(n_samples, size=n_samples, replace=True)
            X_boot = X[boot_idx]
            y_boot = y[boot_idx]

            tree = DecisionTreeRegressor(
                max_depth=self.max_depth,
                min_samples_split=self.min_samples_split,
                min_samples_leaf=self.min_samples_leaf,
                max_features=self.max_features,
                random_state=tree_seed
            )
            tree.fit(X_boot, y_boot)
            self.trees.append(tree)
            total_importances += tree.feature_importances_

        # Normalize feature importances
        imp_sum = np.sum(total_importances)
        if imp_sum > 0:
            self.feature_importances_ = total_importances / imp_sum
        else:
            self.feature_importances_ = np.ones(n_features) / n_features

        return self

    def predict(self, X):
        X = np.asarray(X, dtype=np.float64)
        if len(self.trees) == 0:
            raise ValueError("Model is not fitted yet.")
        tree_preds = np.array([tree.predict(X) for tree in self.trees])
        return np.mean(tree_preds, axis=0)

    def save(self, file_path):
        with open(file_path, "wb") as f:
            pickle.dump(self, f)

    @classmethod
    def load(cls, file_path):
        with open(file_path, "rb") as f:
            return pickle.load(f)
