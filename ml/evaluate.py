import os
import csv
import pickle
import numpy as np
from model import RandomForestRegressor, DecisionTreeRegressor, DecisionTreeNode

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


def evaluate_model(model_path="backend/models/model.pkl", dataset_path="ml/dataset.csv"):
    if not os.path.exists(model_path):
        print(f"Model not found at {model_path}. Please run ml/train.py first.")
        return

    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}.")
        return

    with open(model_path, "rb") as f:
        model = pickle.load(f)

    X, y = load_dataset(dataset_path)

    y_pred = model.predict(X)

    mae = float(np.mean(np.abs(y - y_pred)))
    mse = float(np.mean((y - y_pred) ** 2))
    rmse = float(np.sqrt(mse))

    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    ss_res = float(np.sum((y - y_pred) ** 2))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0

    print("\n" + "="*60)
    print("      GITSCORE ML MODEL EVALUATION REPORT")
    print("="*60)
    print(f"Total Dataset Size:    {len(y)} samples")
    print(f"Number of Features:    {len(FEATURE_COLUMNS)}")
    print(f"Mean Absolute Error:   {mae:.3f} points")
    print(f"Root Mean Sq Error:    {rmse:.3f} points")
    print(f"R² Score (Variance):   {r2:.4f}")
    print("="*60)

    # Feature Importance Breakdown
    if hasattr(model, "feature_importances_") and model.feature_importances_ is not None:
        importances = model.feature_importances_
        sorted_indices = np.argsort(importances)[::-1]
        print("\nFeature Importance Rankings:")
        print(f"{'Rank':<5} {'Feature Name':<32} {'Importance (%)':<15}")
        print("-" * 55)
        for rank, idx in enumerate(sorted_indices, 1):
            print(f"{rank:<5} {FEATURE_COLUMNS[idx]:<32} {importances[idx]*100:>10.2f}%")
        print("-" * 55)

    print("\nSample Predictions vs True Values:")
    np.random.seed(42)
    sample_indices = np.random.choice(len(y), size=min(5, len(y)), replace=False)
    for i, idx in enumerate(sample_indices, 1):
        actual = y[idx]
        pred = y_pred[idx]
        diff = pred - actual
        print(f" Sample #{i}: Actual={actual:5.1f} | Predicted={pred:5.1f} | Residual={diff:+5.1f}")
    print("="*60 + "\n")


if __name__ == "__main__":
    evaluate_model()
