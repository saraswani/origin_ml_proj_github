import os
import csv
import json
import pickle
import numpy as np

# Try importing sklearn, fall back to pure NumPy implementation
try:
    from sklearn.ensemble import RandomForestRegressor as SklearnRF
    SKLEARN_AVAILABLE = True
except Exception:
    SKLEARN_AVAILABLE = False

from model import RandomForestRegressor as PureNumpyRF

FEATURE_COLUMNS = [
    "followers",
    "following",
    "public_repos",
    "account_age_days",
    "total_stars",
    "total_forks",
    "avg_stars_per_repo",
    "avg_forks_per_repo",
    "recent_updated_repos",
    "pct_recent_updated",
    "active_repos",
    "num_languages",
    "has_profile_readme",
    "has_bio",
    "profile_completeness",
    "repo_description_completeness",
    "repo_license_presence",
    "pct_repos_with_readme",
    "activity_proxy_score"
]

TARGET_COLUMN = "score"


def load_dataset(dataset_path):
    with open(dataset_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    X = []
    y = []
    for r in rows:
        X.append([float(r[col]) for col in FEATURE_COLUMNS])
        y.append(float(r[TARGET_COLUMN]))

    return np.array(X, dtype=np.float64), np.array(y, dtype=np.float64)


def calculate_metrics(y_true, y_pred):
    mae = float(np.mean(np.abs(y_true - y_pred)))
    mse = float(np.mean((y_true - y_pred) ** 2))
    rmse = float(np.sqrt(mse))
    
    # R2 calculation
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    return mae, rmse, r2


def train_model(
    dataset_path="ml/dataset.csv",
    model_output_path="backend/models/model.pkl",
    metadata_output_path="backend/models/model_metadata.json"
):
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}. Generating dataset...")
        from generate_dataset import generate_dataset
        generate_dataset(output_path=dataset_path)

    X, y = load_dataset(dataset_path)
    n_samples = len(y)
    print(f"Loaded dataset with {n_samples} records and {X.shape[1]} features.")

    # Train / Test split 80/20
    np.random.seed(42)
    indices = np.random.permutation(n_samples)
    split_idx = int(0.80 * n_samples)
    train_idx, test_idx = indices[:split_idx], indices[split_idx:]

    X_train, y_train = X[train_idx], y[train_idx]
    X_test, y_test = X[test_idx], y[test_idx]

    print("Training Random Forest Regressor...")
    model = PureNumpyRF(
        n_estimators=100,
        max_depth=12,
        min_samples_split=4,
        min_samples_leaf=2,
        max_features="sqrt",
        random_state=42
    )

    model.fit(X_train, y_train)

    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    mae_train, rmse_train, r2_train = calculate_metrics(y_train, y_pred_train)
    mae_test, rmse_test, r2_test = calculate_metrics(y_test, y_pred_test)

    print("\n" + "="*50)
    print("MODEL EVALUATION METRICS")
    print("="*50)
    print(f"Train - MAE: {mae_train:.3f}, RMSE: {rmse_train:.3f}, R²: {r2_train:.4f}")
    print(f"Test  - MAE: {mae_test:.3f}, RMSE: {rmse_test:.3f}, R²: {r2_test:.4f}")
    print("="*50)

    # Feature Importance
    importances = model.feature_importances_
    feat_imp = sorted(zip(FEATURE_COLUMNS, importances), key=lambda x: x[1], reverse=True)
    print("\nFeature Importances:")
    for feat, imp in feat_imp:
        print(f"  - {feat:30s}: {imp * 100:.2f}%")

    os.makedirs(os.path.dirname(model_output_path), exist_ok=True)
    with open(model_output_path, "wb") as f:
        pickle.dump(model, f)
    print(f"\nModel saved to: {model_output_path}")

    # Also save to ml/
    with open("ml/model.pkl", "wb") as f:
        pickle.dump(model, f)

    metadata = {
        "model_type": "RandomForestRegressor",
        "n_estimators": 100,
        "max_depth": 12,
        "features": FEATURE_COLUMNS,
        "metrics": {
            "test_mae": round(float(mae_test), 3),
            "test_rmse": round(float(rmse_test), 3),
            "test_r2": round(float(r2_test), 4)
        },
        "feature_importances": {feat: round(float(imp), 4) for feat, imp in feat_imp},
        "note": "Score is an experimental benchmark based on public GitHub activity and profile signals. It is not a measure of programming ability."
    }

    with open(metadata_output_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)
    print(f"Metadata saved to: {metadata_output_path}")

    return model, metadata


if __name__ == "__main__":
    train_model()
