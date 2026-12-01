# EU ETS Fundamental Supply–Demand Analysis (2013–2025)

## Purpose & Data Source
This project analyzes the fundamental supply–demand balance of the European Union Emissions Trading System (EU ETS) across Phase 3 and Phase 4 (2013–2025) to track primary allowance supply against verified emissions and identify structural net buyers ("short") versus surplus holders ("long"). All data is sourced from the European Environment Agency (EEA) / EU Transaction Log (EUTL) registry dataset (`eu-ets.csv` via Datahub.io).

## Methodology
Using Python (`pandas` and `matplotlib` in `eu_ets_analysis.py`), the dataset was filtered to individual years (`2013–2025`), converted to Million Tonnes (Mt), and aggregated across the three non-overlapping top-level scopes—Stationary (`20-99`), Aviation (`10`), and Maritime (`50`)—to prevent double-counting.
* **Reconciliation Check:** Confirmed that `20-99 All stationary installations` equals the exact sum of `20 Combustion of fuels` plus `21-99 All industrial installations` (`Diff_Check = 0.00 Mt` in both 2024 and 2025).
* **Country Ranking:** Excluded EU-wide auction funds (`Innovation fund`, `Modernisation Fund`, `NER 300 auctions`, and `RRF`) when ranking the Top 10 emitting countries.

## Key Conclusions
* **Structural Deficit:** Verified emissions fell 45% from `1,961.43 Mt` (2013) to `1,077.58 Mt` (2025). In 2025, primary supply (`1,031.34 Mt` = `492.61 Mt` free allocation + `538.74 Mt` auctions) trailed emissions, leaving a `-46.23 Mt` annual deficit.
* **Power Drives Demand:** Combustion (`20`) is the dominant structural buyer at `-489.84 Mt` in 2025 (`65.32 Mt` free allocation vs. `555.15 Mt` emissions), sourcing roughly 88% of its compliance needs from auctions or the secondary market.
* **Industry Flipped Long:** Industrial installations (`21-99`) shifted from `-16.14 Mt` (2024) to `+8.75 Mt` (2025) as emissions fell faster (`-8.4%` YoY) than free allocations (`-2.9%` YoY).
* **Transport Tightens Demand:** Aviation (`-46.85 Mt`) and Maritime (`-57.03 Mt`, zero free allocation) add growing structural buying pressure alongside stationary installations.
* **Country Concentration:** Germany (`278.87 Mt`; `-163.62 Mt` net), Poland (`115.11 Mt`; `-77.29 Mt` net), and Italy (`111.97 Mt`; `-70.91 Mt` net) lead the market, accounting for `47%` (`505.95 Mt`) of total 2025 verified emissions.

---

## Charts

### 1. Primary Supply vs. Verified Emissions (2013–2025)
![Annual Supply vs Emissions](chart1_annual_balance.png)

### 2. 2025 Sector Net Positions (Free Allocation minus Emissions)
![2025 Sector Net Positions](chart2_sector_positions_2025.png)

### 3. Top 10 Countries: 2025 Verified Emissions vs. Free Allocation
![Top 10 Countries 2025](chart3_top10_countries_2025.png)
