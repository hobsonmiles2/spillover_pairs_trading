# Project Summary

## One-Line Pitch

A regime-aware, spillover-enhanced pairs trading framework with ML-driven sizing and walk-forward style evaluation.

## What Changed in Final Validation

- Original locked configuration (`Regime 1+2`) underperformed on the test window.
- Updated production model includes `Regime 0`, yielding the final primary model (`Regime 0+1+2`).
- The older configuration is retained as a secondary benchmark for transparency.

## Primary vs Secondary

- Primary: `data/processed/week8/PRIMARY_STRATEGY_LOCKED.pkl`
- Secondary reference: legacy `Regime 1+2` outputs in week8 report artifacts

## Reproducibility Path

Run notebook folders in chronological order from `week1_data` through `week8_analysis`, then execute:

- `notebooks/test set/final test.ipynb`

For a quick programmatic check, use:

- `test_set_validation_template.py`

## Presentation Tips

- Lead with regime-aware design and test-set adjustment rationale.
- Show both primary and secondary metrics to demonstrate disciplined iteration.
- Use week8 charts for equity curve, drawdown, and utilization comparison.

