import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD & CLEAN DATA
df = pd.read_csv('eu-ets.csv', low_memory=False)
df['value'] = pd.to_numeric(df['value'], errors='coerce').fillna(0)

# Keep individual years from Phase 3 & Phase 4 (2013-2025)
years = [str(y) for y in range(2013, 2026)]
df_clean = df[df['year'].isin(years)].copy()

# Top-level non-overlapping scopes (Stationary + Aviation + Maritime)
top_scopes = ['20-99 All stationary installations', '10 Aviation', '50']

# 2. ANNUAL SUPPLY-DEMAND BALANCE (2013-2025, Mt)
metrics = [
    '1.1 Freely allocated allowances',
    '1.3 Allowances auctioned or sold (EUAs and EUAAs)',
    '2. Verified emissions'
]

macro = df_clean[
    (df_clean['main_activity_name'].isin(top_scopes)) &
    (df_clean['citl_information'].isin(metrics))
]

balance = macro.groupby(['year', 'citl_information'])['value'].sum().unstack(fill_value=0) / 1_000_000
balance.columns = ['Free_Alloc_Mt', 'Auctions_Mt', 'Emissions_Mt']

balance['Total_Supply_Mt'] = balance['Free_Alloc_Mt'] + balance['Auctions_Mt']
balance['Net_Balance_Mt'] = balance['Total_Supply_Mt'] - balance['Emissions_Mt']
balance['Cum_Balance_Mt'] = balance['Net_Balance_Mt'].cumsum()
balance['Emissions_YoY_%'] = balance['Emissions_Mt'].pct_change() * 100

print("=== 1. EU ETS ANNUAL SUPPLY-DEMAND BALANCE (2013-2025, Mt) ===")
print(balance.round(2).to_string())

# Chart 1: Total Supply vs. Verified Emissions
balance[['Total_Supply_Mt', 'Emissions_Mt']].plot(
    kind='line', marker='o', title='EU ETS Primary Supply vs. Verified Emissions (2013-2025)'
)
plt.ylabel('Million Tonnes (Mt)')
plt.grid(True)
plt.tight_layout()
plt.savefig('chart1_annual_balance.png')
plt.show()

# 3. RECONCILIATION CHECK (STATIONARY = COMBUSTION + INDUSTRY)
rec_sectors = [
    '20-99 All stationary installations',
    '20 Combustion of fuels',
    '21-99 All industrial installations (excl. combustion)'
]

rec = df_clean[
    (df_clean['year'].isin(['2024', '2025'])) &
    (df_clean['citl_information'] == '2. Verified emissions') &
    (df_clean['main_activity_name'].isin(rec_sectors))
].groupby(['year', 'main_activity_name'])['value'].sum().unstack(fill_value=0) / 1_000_000

rec['Diff_Check'] = rec['20-99 All stationary installations'] - (
    rec['20 Combustion of fuels'] + rec['21-99 All industrial installations (excl. combustion)']
)

print("\n=== 2. RECONCILIATION CHECK: STATIONARY = POWER + INDUSTRY (Mt) ===")
print(rec.round(2).to_string())

# 4. SECTOR NET POSITIONS (2024 vs 2025, Mt)
main_sectors = [
    '20 Combustion of fuels',
    '21-99 All industrial installations (excl. combustion)',
    '10 Aviation',
    '50'
]

sec = df_clean[
    (df_clean['year'].isin(['2024', '2025'])) &
    (df_clean['main_activity_name'].isin(main_sectors)) &
    (df_clean['citl_information'].isin(['1.1 Freely allocated allowances', '2. Verified emissions']))
].groupby(['year', 'main_activity_name', 'citl_information'])['value'].sum().unstack(fill_value=0) / 1_000_000

sec.columns = ['Free_Alloc_Mt', 'Emissions_Mt']
sec['Net_Position_Mt'] = sec['Free_Alloc_Mt'] - sec['Emissions_Mt']

print("\n=== 3. SECTOR NET POSITIONS (2024 vs 2025, Mt) ===")
print(sec.round(2).to_string())

# Chart 2: 2025 Sector Net Position (Short vs. Long)
sec.loc['2025', 'Net_Position_Mt'].sort_values().plot(
    kind='barh', title='2025 Sector Net Position: Free Allocation minus Emissions (Mt)'
)
plt.xlabel('Million Tonnes (Mt)')
plt.axvline(0, color='black')
plt.tight_layout()
plt.savefig('chart2_sector_positions_2025.png')
plt.show()

# 5. TOP 10 COUNTRIES BY 2025 EMISSIONS (Mt)
exclude_funds = ['Innovation fund', 'Modernisation Fund', 'NER 300 auctions', 'RRF']

ctry = df_clean[
    (df_clean['year'] == '2025') &
    (~df_clean['country_code'].isin(exclude_funds)) &
    (df_clean['main_activity_name'].isin(top_scopes)) &
    (df_clean['citl_information'].isin(['1.1 Freely allocated allowances', '2. Verified emissions']))
].groupby(['country_code', 'citl_information'])['value'].sum().unstack(fill_value=0) / 1_000_000

ctry.columns = ['Free_Alloc_Mt', 'Emissions_Mt']
ctry['Net_Position_Mt'] = ctry['Free_Alloc_Mt'] - ctry['Emissions_Mt']
top10 = ctry.sort_values('Emissions_Mt', ascending=False).head(10)

print("\n=== 4. TOP 10 COUNTRIES BY 2025 EMISSIONS (Mt) ===")
print(top10.round(2).to_string())

# Chart 3: Top 10 Countries Emissions vs. Free Allocation
top10[['Emissions_Mt', 'Free_Alloc_Mt']].plot(
    kind='bar', title='Top 10 EU ETS Countries: 2025 Emissions vs. Free Allocation (Mt)'
)
plt.ylabel('Million Tonnes (Mt)')
plt.tight_layout()
plt.savefig('chart3_top10_countries_2025.png')
plt.show()
