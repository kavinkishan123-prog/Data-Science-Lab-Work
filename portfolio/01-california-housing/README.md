# California Housing: a transparent regression baseline

Predicts median district house value in USD from California's 1990 census block-group features. The project compares a least-squares linear model with a train-mean baseline, imputes missing bedrooms using training-set medians, and reports holdout error in dollars.

## Run

```bash
python download_data.py
python analyze.py
```

Requires Python, pandas, and NumPy. The source file is downloaded on demand and is not committed here.

## Source and limits

Dataset: [California Housing data and notes](https://github.com/ageron/handson-ml/blob/master/datasets/housing/README.md). It is a modified version of the California Housing data built from 1990 census records; this analysis does not present it as current housing prices. The source documents 20,640 block groups and 207 missing bedroom counts. A random split can overstate geographic generalization because neighboring districts may appear on both sides.

On seed 42, the 4,128-row holdout produced **$49,843 MAE**, **$68,572 RMSE**, and **R² 0.651**, compared with **$91,532 MAE** for the train-mean baseline. Generated metrics and holdout predictions are in `results/` after running the analysis. This is an educational baseline, not a valuation service.
