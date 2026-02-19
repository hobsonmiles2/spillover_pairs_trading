# Spillover-Enhanced Pairs Trading: Ticker Universe

## Overview
This directory contains the ticker universe for the spillover-enhanced pairs trading strategy, focusing initially on three sectors with strong spillover dynamics validated in dissertation research:

- **Energy**: 30 current tickers
- **Financials**: 89 current tickers  
- **Industrials**: 67 current tickers
- **Total Current**: 186 tickers
- **Historical Augmentation**: 20 additional tickers for survivorship bias mitigation

## File Structure

```
data/
├── tickers/
│   ├── russell1000_target_sectors.csv       # Main file: all 186 current tickers
│   ├── energy_tickers.csv                   # Energy sector only (30)
│   ├── financials_tickers.csv               # Financials sector only (89)
│   ├── industrials_tickers.csv              # Industrials sector only (67)
│   ├── historical_augmentation.csv          # 20 delisted/acquired companies
│   └── README.md                            # This file
├── raw/
│   ├── prices/                              # Downloaded price data (to be populated)
│   └── volume/                              # Volume data (to be populated)
└── processed/                               # Cleaned/processed data (future)
```

## Ticker Selection Rationale

### Current Universe (186 stocks)
**Why These Sectors?**
Your dissertation research confirmed these three sectors exhibit:
1. **High spillover intensity**: Transmission effects are measurable and persistent
2. **Asymmetric relationships**: Clear leader-follower dynamics exist
3. **Sufficient depth**: Enough stocks for 50-200+ pairs

**Energy (30 stocks)**
- Integrated majors (XOM, CVX)
- E&P independents (EOG, DVN, FANG)
- Service companies (SLB, HAL, BKR)
- Midstream/transport (KMI, OKE)
- Refiners (MPC, PSX, VLO)

Why energy works: Oil price shocks transmit with clear 1-2 week lags. Crude → E&Ps → refiners → service cos.

**Financials (89 stocks)**
- Money center banks (JPM, BAC, C, GS, MS)
- Regional banks (PNC, USB, TFC, CFG)
- Insurance (PGR, ALL, CB, TRV)
- Asset managers (BLK, BX, KKR, APO)
- Exchanges (CME, ICE, CBOE)
- Payments (V, MA, PYPL, AXP)

Why financials work: Credit spread shocks transmit through banking system. Yield curve moves hit banks → insurance → asset managers.

**Industrials (67 stocks)**
- Aerospace & defense (BA, RTX, LMT, NOC, GD)
- Machinery (CAT, DE, ITW, ETN)
- Transportation (UPS, FDX, CSX, UNP, NSC)
- Building products (CARR, JCI, LII)

Why industrials work: ISM data → heavy equipment → construction → logistics chain

### Historical Augmentation (20 stocks)
**Purpose**: Avoid survivorship bias in backtesting

Critical additions:
- **CHK (Chesapeake Energy)**: Bankruptcy 2020 - tests energy sector contagion
- **LEH (Lehman Brothers)**: Bankruptcy 2008 - ultimate stress test
- **BSC (Bear Stearns)**: Acquired 2008 - tests pair dissolution under stress
- **APC (Anadarko)**: Acquired 2019 by OXY for $38B - major M&A event
- **GE breakup**: Tests structural breaks (pre-split GE → GE/GEV/GEHC)

**Why this matters**: 
If you only backtest survivors, your strategy will show artificially high Sharpe ratios. Real trading hits bankruptcies, acquisitions, and delisting events. Including these tests robustness.

## Data Quality Notes

### What's Missing (Intentional)
1. **REITs**: Excluded from current focus (interest rate dominated, less stock-specific spillover)
2. **Utilities**: Excluded (stable but slow mean reversion, may not meet 20-30 day holding target)
3. **Consumer/Healthcare/Tech**: Phase 2 expansion candidates

### What's Incomplete (To Add)
1. **Full Russell 1000**: Current file has ~186 of 1,000 stocks
   - You can expand to full universe after Phase 1 validation
   - Wikipedia source: https://en.wikipedia.org/wiki/Russell_1000_Index

2. **Point-in-Time Membership**: 
   - Current list reflects Dec 2024 constituents
   - Ideal: Russell 1000 constituents as of Jan 2010, 2011, 2012... 2025
   - Requires: Bloomberg Terminal, CRSP, or Compustat subscription
   - Alternative: Manually augment with major adds/drops each year

3. **Micro-cap survivors**: 
   - Stocks that were <$2B in 2010 but grew into R1000
   - Won't be captured in current list

## Next Steps (Week 1 of Roadmap)

### Phase 1A: Data Download (Current 186 tickers)
```python
# Download 15 years of data (2010-01-01 to 2025-12-31)
# Sources: Yahoo Finance (free), or Bloomberg/Refinitiv
# Required fields:
#   - Date, Open, High, Low, Close, Adj Close, Volume
```

### Phase 1B: Data Validation
```python
# Check for:
# - Missing data (handle de-listings, stock splits)
# - Corporate actions (merges, spinoffs)
# - Volume filters (exclude low liquidity)
# - Price filters (>$5 to avoid penny stock issues)
```

### Phase 1C: Liquidity Filters
From roadmap requirements:
- Average daily volume >$5M
- Price >$5
- Excludes ADRs with primary listing elsewhere (FX contamination)

Apply these filters and create `russell1000_filtered.csv`

## Sector Expansion Strategy (Post-Validation)

If proof-of-concept succeeds with current 186 stocks:

**High Priority Adds** (50-100 stocks each):
1. **Healthcare/Biotech**: FDA approval shocks create clear transmission
2. **Consumer Discretionary**: Supply chain spillovers (Amazon/Walmart dynamics)

**Medium Priority**:
3. **Technology**: High correlation but less asymmetric spillovers
4. **Materials**: Commodity price transmission (copper, steel, chemicals)

**Research Questions to Resolve First**:
- Do spillovers work across sectors? (Energy → Industrials via oil input costs)
- Or should pairs be strictly within-sector?
- Your proof-of-concept was within-energy, so start conservative

## Files to Create Next (Week 1)

```bash
# 1. Download script
/scripts/download_prices.py

# 2. Validation script  
/scripts/validate_data.py

# 3. Apply liquidity filters
/scripts/apply_filters.py

# 4. Save processed data
/data/processed/prices_cleaned.parquet  # Parquet for speed
/data/processed/returns.parquet
/data/processed/volume.parquet
```

## Critical Design Decisions

### 1. Should you download the full R1000?
**Recommendation: Not yet**

Pros of expanding now:
- More pair candidates
- Better sector diversification

Cons (why to wait):
- 186 → 1000 tickers = 5× longer download time
- Data storage: 15 years × 1000 stocks × ~3800 days = ~50GB raw data
- Your proof-of-concept succeeded with 28 energy stocks → 186 gives you plenty of runway

**Decision**: Stick with 186 for Weeks 1-4. If Sharpe > 1.2 by Week 8, then expand.

### 2. Point-in-time constituents or static list?
**Recommendation: Static list for Phase 1, proper PIT for Phase 2**

Static (current approach):
- ✓ Fast to implement
- ✓ 186 stocks already includes major players from 2010-2025
- ✓ Historical augmentation catches biggest survivorship issues
- ✗ Misses ~100-200 stocks that exited index
- ✗ Includes ~50 stocks that joined post-2020

Proper PIT (future):
- ✓ Academically rigorous
- ✓ Eliminates all survivorship bias
- ✗ Requires $$ data subscription
- ✗ Overkill for proof-of-concept

**Decision**: Use current list + historical augmentation for now. If strategy is fund-worthy, invest in proper PIT data.

### 3. How to handle corporate actions?
**Recommendation: Use Yahoo Finance adjusted prices**

Yahoo's `Adj Close` already handles:
- Stock splits (Tesla 5:1 in 2020)
- Dividends (adjust for ex-div)
- Spinoffs (some - not perfect)

Manual fixes needed for:
- Mergers: Mark as "pair dissolved" when one ticker disappears
- Bankruptcies: CHK delisted in 2020 - handle explicitly
- Ticker changes: Track via historical augmentation file

## Data Sources

### Free Options
**Yahoo Finance** (recommended for Phase 1):
- Coverage: Good (Russell 1000)
- History: Excellent (back to 1990s)
- Quality: 95% accurate after cleaning
- Cost: Free
- API: `yfinance` Python package

### Institutional Options (Phase 2)
**Bloomberg Terminal**: $2k/month, perfect PIT data
**Refinitiv Eikon**: $1k/month, good alternatives
**CRSP via WRDS**: Academic access, gold standard for research

## Questions to Answer This Week

1. **Do you want to manually add the full R1000 now, or wait?**
   - My vote: Wait until proof-of-concept succeeds

2. **Which sectors should we add after Energy/Financials/Industrials?**
   - My vote: Healthcare (strong spillovers from FDA decisions)

3. **Should we use daily or intraday data?**
   - Roadmap suggests daily for Phase 1
   - Intraday = 5-min bars = 78× more data but potentially higher Sharpe

## Contact & Updates

This README will be updated as the project progresses. Key milestones:

- ✅ Week 1: Ticker universe defined (YOU ARE HERE)
- ⬜ Week 1: Data downloaded and validated
- ⬜ Week 2: Pair universe constructed
- ⬜ Week 3: Spillover calculations complete
- ⬜ Week 8: Full backtest results

---
**Last Updated**: December 2024
**Status**: Phase 1A Complete (Ticker Selection)
**Next**: Data Download & Validation
