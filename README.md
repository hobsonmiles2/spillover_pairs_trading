# Spillover-Enhanced Pairs Trading

A systematic equities pairs trading project that combines spillover structure, regime detection, and ML-assisted sizing.

## Project Status

- Primary model: `Regime 0+1+2` daily long-only strategy (locked after test validation).
- Secondary benchmark: original `Regime 1+2` configuration.
- Test period used for final validation: `2022-01-01` to `2024-12-31`.

## Strategy Stack

1. Pair universe construction and filtering
2. Spillover and lead-lag analysis (Diebold-Yilmaz framework)
3. Regime detection (HMM-based market state modeling)
4. Feature engineering and sector-aware ML models
5. Backtesting and test-set validation
6. Optional options overlay analysis

## Final Validation Snapshot

- Validation window (`2019-2021`) Sharpe: `2.145`
- Test window (`2022-2024`) primary model Sharpe: `1.295`
- Secondary benchmark Sharpe on test: `0.479`
- Primary model improved capital utilization substantially by including Regime 0

## Repo Layout

```text
spillover_pairs_trading/
  config/          # Config files (YAML, run settings)
  data/            # Raw and processed datasets + artifacts
  docs/            # Presentation and project docs
  notebooks/       # Week-by-week research and backtesting notebooks
  src/             # Source package notes and structure guidance
  tests/           # Unit/integration tests
```

## Quick Start

```bash
python -m pip install -r requirements.txt
```

Main workflow entrypoint is notebook-driven:

1. `notebooks/week1_data/`
2. `notebooks/week2_pairs/`
3. `notebooks/week3_spillovers/`
4. `notebooks/week4_regimes/`
5. `notebooks/week5_features/`
6. `notebooks/week6_ml/`
7. `notebooks/week7_backtest/`
8. `notebooks/week8_analysis/`
9. `notebooks/test set/final test.ipynb`

## Key Final Artifacts

- `data/processed/week8/PRIMARY_STRATEGY_LOCKED.pkl`
- `data/processed/week8/primary_strategy_config.pkl`
- `data/processed/week8/STRATEGY_V2_LOCKED.pkl` (compatibility alias)
- `data/processed/week8/strategy_v2_config.pkl` (compatibility alias)
- `data/processed/week8/STRATEGY_V2_FINAL_REPORT.txt`
- `data/processed/week8/test_validation_results.pkl`

`test_set_validation_template.py` loads the primary strategy alias first and falls back to legacy names for compatibility.

## Notes

- This repository includes large local data artifacts under `data/processed/`.
- For public GitHub presentation, consider publishing only selected artifacts and charts.

