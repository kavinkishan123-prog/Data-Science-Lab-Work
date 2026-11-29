"""California district value baseline with a deterministic holdout split."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "housing.csv"
RESULTS = ROOT / "results"
TARGET = "median_house_value"


def metrics(actual, predicted):
    residual = actual - predicted
    return {
        "mae_usd": float(np.mean(np.abs(residual))),
        "rmse_usd": float(np.sqrt(np.mean(residual**2))),
        "r2": float(1 - np.sum(residual**2) / np.sum((actual - actual.mean())**2)),
    }


def main():
    df = pd.read_csv(DATA)
    if TARGET not in df or "ocean_proximity" not in df:
        raise ValueError("Unexpected California Housing columns")
    y = df[TARGET].to_numpy(dtype=float)
    features = pd.get_dummies(df.drop(columns=TARGET), columns=["ocean_proximity"], dtype=float)
    x = features.to_numpy(dtype=float)
    rng = np.random.default_rng(42)
    order = rng.permutation(len(df))
    cut = int(len(df) * 0.8)
    train_idx, test_idx = order[:cut], order[cut:]
    x_train, x_test = x[train_idx].copy(), x[test_idx].copy()
    medians = np.nanmedian(x_train, axis=0)
    x_train = np.where(np.isnan(x_train), medians, x_train)
    x_test = np.where(np.isnan(x_test), medians, x_test)
    means, stds = x_train.mean(axis=0), x_train.std(axis=0)
    stds[stds == 0] = 1
    x_train = (x_train - means) / stds
    x_test = (x_test - means) / stds
    design_train = np.column_stack([np.ones(len(x_train)), x_train])
    design_test = np.column_stack([np.ones(len(x_test)), x_test])
    coefficients = np.linalg.lstsq(design_train, y[train_idx], rcond=None)[0]
    predictions = design_test @ coefficients
    baseline = np.full(len(test_idx), y[train_idx].mean())
    result = {
        "dataset": "California Housing (1990 census block groups)",
        "rows": int(len(df)), "features": int(x.shape[1]), "missing_total_bedrooms": int(df["total_bedrooms"].isna().sum()),
        "train_rows": int(len(train_idx)), "test_rows": int(len(test_idx)), "seed": 42,
        "target_units": "USD", "linear_regression": metrics(y[test_idx], predictions),
        "mean_baseline": metrics(y[test_idx], baseline),
        "median_value_by_ocean_proximity": df.groupby("ocean_proximity")[TARGET].mean().round(4).to_dict(),
        "limitations": ["1990 census values are historical, not current market prices.", "A random split can place nearby districts in both train and test sets; spatial generalization may be lower.", "This model is an educational baseline, not a valuation tool."],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "metrics.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    pd.DataFrame({"actual_usd": y[test_idx], "predicted_usd": predictions, "residual_usd": y[test_idx] - predictions}).to_csv(RESULTS / "holdout_predictions.csv", index=False)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
