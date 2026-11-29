"""Predict final Mathematics grade from earlier academic and attendance fields."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent


def metric(actual, predicted):
    err = actual - predicted
    return {"mae_grade_points": float(np.mean(np.abs(err))), "rmse_grade_points": float(np.sqrt(np.mean(err**2))), "r2": float(1 - np.sum(err**2) / np.sum((actual - actual.mean())**2))}


def main():
    df = pd.read_csv(ROOT / "data" / "student-mat.csv", sep=";")
    columns = ["G1", "G2", "studytime", "failures", "absences"]
    x = df[columns].to_numpy(dtype=float)
    y = df["G3"].to_numpy(dtype=float)
    rng = np.random.default_rng(42)
    order = rng.permutation(len(df)); cut = int(.8 * len(df))
    train_idx, test_idx = order[:cut], order[cut:]
    train_x, test_x = x[train_idx], x[test_idx]
    means, stds = train_x.mean(axis=0), train_x.std(axis=0)
    stds[stds == 0] = 1
    train_x, test_x = (train_x - means) / stds, (test_x - means) / stds
    train_design = np.column_stack([np.ones(len(train_x)), train_x])
    test_design = np.column_stack([np.ones(len(test_x)), test_x])
    weights = np.linalg.lstsq(train_design, y[train_idx], rcond=None)[0]
    predicted = test_design @ weights
    baseline = np.full(len(test_idx), y[train_idx].mean())
    result = {
        "dataset": "UCI Student Performance - Mathematics course",
        "rows": int(len(df)), "train_rows": int(len(train_idx)), "test_rows": int(len(test_idx)), "seed": 42,
        "final_grade_mean": float(y.mean()), "final_grade_median": float(np.median(y)),
        "linear_regression": metric(y[test_idx], predicted), "mean_baseline": metric(y[test_idx], baseline),
        "correlation_G2_G3": float(np.corrcoef(df["G2"], df["G3"])[0, 1]),
        "features": columns,
        "limitations": ["Only 395 students from two Portuguese schools are included.", "G1 and G2 are earlier-period grades and may not be available at the start of a course.", "Associations do not establish causes; predictions should not be used to make high-stakes decisions."],
    }
    out = ROOT / "results"; out.mkdir(exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    pd.DataFrame({"actual_G3": y[test_idx], "predicted_G3": predicted, "residual": y[test_idx] - predicted}).to_csv(out / "holdout_predictions.csv", index=False)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
