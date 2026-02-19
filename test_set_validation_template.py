# Test Set Validation - Daily Long-Only Strategy
# 
# Test Period: 2022-01-01 to 2024-12-31
# Strategy: Daily Long-Only (8% position size)
# 
# This notebook validates the winning strategy from Week 8 on unseen test data

# Cell 1: Load Strategy & Data
import pandas as pd
import numpy as np
import pickle
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
WEEK8_DIR = BASE_DIR / "data" / "processed" / "week8"

# Load primary strategy (with fallback order)
strategy_candidates = [
    WEEK8_DIR / "PRIMARY_STRATEGY_LOCKED.pkl",
    WEEK8_DIR / "STRATEGY_V2_LOCKED.pkl",
    WEEK8_DIR / "FINAL_STRATEGY_COMPLETE_PACKAGE.pkl",
]

strategy = None
loaded_strategy_path = None
for candidate in strategy_candidates:
    if candidate.exists():
        with open(candidate, "rb") as f:
            strategy = pickle.load(f)
        loaded_strategy_path = candidate.name
        break

if strategy is None:
    raise FileNotFoundError("No strategy package found in data/processed/week8")

print("Strategy loaded:")
print(f"  Artifact: {loaded_strategy_path}")
print(f"  Name: {strategy['strategy_name']}")
print(f"  Validation Sharpe: {strategy['validation_performance']['sharpe']:.3f}")
print(f"  Validation Return: {strategy['validation_performance']['return']*100:+.2f}%")

# Cell 2: Run Test Set Backtest
# [Code to run backtest on 2022-2024 data]

# Cell 3: Compare Test vs Validation
# [Performance comparison analysis]

# Cell 4: Regime-Specific Analysis
# [How did strategy perform in different market regimes during test?]

# Cell 5: Final Decision
# [Lock strategy or iterate further]
