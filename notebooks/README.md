# Notebook Guide

## Recommended Execution Order

1. `week1_data/` - ingest and clean market/macro data
2. `week2_pairs/` - build candidate pair universe
3. `week3_spillovers/` - compute spillover and rolling pair signals
4. `week4_regimes/` - regime detection and regime-linked datasets
5. `week5_features/` - feature engineering for ML and backtest inputs
6. `week6_ml/` - train and package sector/regime models
7. `week7_backtest/` - strategy backtests and optimization
8. `week8_analysis/` - strategy selection and final package prep
9. `test set/final test.ipynb` - final test-set validation and lock
10. `week9_options/` - optional options-overlay extension

## Most Relevant Backtesting Notebooks

- `week7_backtest/backtest_final.ipynb`: writes final strategy package artifacts.
- `week7_backtest/Regime optimization.ipynb`: generates regime-specialist analysis used upstream.
- `week7_backtest/Revised_backtest.ipynb`: builds comparative backtest result sets consumed by optimization steps.

## Final Test Notes

- Primary model for presentation: `Regime 0+1+2` (daily long-only).
- Secondary benchmark: `Regime 1+2`.
- `test set/final test.ipynb` and `test_set_validation_template.py` now prioritize primary artifacts.

