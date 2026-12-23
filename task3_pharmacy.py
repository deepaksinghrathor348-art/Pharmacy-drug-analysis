## Task 3: Pharmacy sales analysis (run each block with Ctrl+Enter in Spyder)

#%% 0. Setup and load
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

DATA = 'pharmacy_sales_sep2025_aug2026.csv'
PALETTE = ['#0072B2', '#E69F00', '#009E73', '#CC79A7', '#56B4E9', '#D55E00']
plt.rcParams.update({'figure.dpi': 110, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})

df = pd.read_csv(DATA, parse_dates=['Date'])
df['Month'] = df['Date'].dt.to_period('M').astype(str)
df['CostOfGoods'] = df['UnitsSold'] * df['UnitCostINR']
df['GrossProfit'] = df['NetRevenueINR'] - df['CostOfGoods']
print(df.shape)                                                    # (5451, 15)

#%% 1. Data check
expected = df['UnitsSold'] * df['UnitPriceINR'] * (1 - df['DiscountPercent'] / 100)
print('Rows where NetRevenueINR does not match:', ((expected - df['NetRevenueINR']).abs() > 0.01).sum())   # 0
print('Blanks:', df.isna().sum().sum(), '| unique TransactionID:', df['TransactionID'].is_unique)         # 0 | True
print(f"Net revenue Rs {df['NetRevenueINR'].sum():,.0f} | gross profit Rs {df['GrossProfit'].sum():,.0f} | "
      f"margin {df['GrossProfit'].sum() / df['NetRevenueINR'].sum():.1%}")      # 732,219 | 215,944 | 29.5%

#%% 2. Monthly revenue and growth for every category
monthly = df.pivot_table(index='Month', columns='Category', values='NetRevenueINR', aggfunc='sum')
growth = monthly.pct_change() * 100
print(monthly.round(0))
print(growth.round(1))
print('Antihistamines Sep-Dec:', monthly['Antihistamines'].iloc[:4].round(0).tolist())    # [6058, 4194, 4944, 3372]
print('Total of the 12 months:', monthly.sum().sum().round(0))                            # 732,219

# like for like: leave out the new Baner store
four = df[df['StoreLocation'] != 'Baner, Pune']
lfl = four.pivot_table(index='Month', columns='Category', values='NetRevenueINR', aggfunc='sum')
lfl_growth = lfl.pct_change() * 100
total_all = monthly.sum(axis=1)
total_four = lfl.sum(axis=1)
print('All stores  Sep -> Aug:', f'{total_all.iloc[-1] / total_all.iloc[0] - 1:+.1%}')    # +14.8%
print('Four stores Sep -> Aug:', f'{total_four.iloc[-1] / total_four.iloc[0] - 1:+.1%}')  # -0.9%

#%% 3. Chart 1: line chart, one line per category (highlight three)
fig, ax = plt.subplots(figsize=(10, 4.6))
highlight = {'Lipid-lowering': PALETTE[0], 'Antihistamines': PALETTE[1], 'Vitamins & supplements': PALETTE[5]}
for c in monthly.columns:
    if c in highlight:
        ax.plot(monthly.index, monthly[c], color=highlight[c], linewidth=2.5, label=c)
    else:
        ax.plot(monthly.index, monthly[c], color='#BBBBBB', linewidth=1.2)
ax.set_ylabel('Net revenue (INR)')
ax.set_title('Lipid-lowering medicines jumped in November and stayed high all year')
ax.legend(frameon=False)
plt.xticks(rotation=45)
plt.tight_layout()
fig.savefig('chart1_monthly_revenue.png', dpi=160)
plt.show()

#%% 4. Chart 2: all stores vs four stores
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(total_all.index, total_all.values, color=PALETTE[0], linewidth=2.5, label='All five stores')
ax.plot(total_four.index, total_four.values, color=PALETTE[5], linewidth=2.5, linestyle='--', label='Four stores open all year')
ax.axvline('2025-11', color='grey', linewidth=1, linestyle=':')
ax.annotate('Baner store opens 15 Nov', ('2025-11', total_all.max()), fontsize=8, color='grey', xytext=(4, 0), textcoords='offset points')
ax.set_ylim(0, total_all.max() * 1.2)
ax.set_ylabel('Net revenue (INR)')
ax.set_title('Without the new Baner store, monthly revenue was flat (-0.9% from Sep to Aug)')
ax.legend(frameon=False, loc='lower right')
plt.xticks(rotation=45)
plt.tight_layout()
fig.savefig('chart2_like_for_like.png', dpi=160)
plt.show()

#%% 5. Chart 3: growth heatmap (category x month)
g = growth.iloc[1:].T
fig, ax = plt.subplots(figsize=(11, 4.4))
im = ax.imshow(g.values, cmap='RdBu', vmin=-60, vmax=60, aspect='auto')
ax.set_xticks(range(g.shape[1])); ax.set_xticklabels(g.columns, rotation=45, ha='right')
ax.set_yticks(range(g.shape[0])); ax.set_yticklabels(g.index)
for i in range(g.shape[0]):
    for j in range(g.shape[1]):
        ax.text(j, i, f'{g.iloc[i, j]:+.0f}', ha='center', va='center', fontsize=8)
fig.colorbar(im, ax=ax, label='Growth on last month (%)')
ax.set_title('Single-month swings are large, so judge a category on the whole year')
plt.tight_layout()
fig.savefig('chart3_growth_heatmap.png', dpi=160)
plt.show()

#%% 6. Generic vs branded
cols = ['UnitsSold', 'NetRevenueINR', 'GrossProfit']
gvb = df.groupby(['Category', 'GenericStatus'])[cols].sum()
gvb['MarginPct'] = gvb['GrossProfit'] / gvb['NetRevenueINR'] * 100
print(gvb.round(1))

units = df.pivot_table(index='Category', columns='GenericStatus', values='UnitsSold', aggfunc='sum')
units['GenericSharePct'] = units['Generic'] / (units['Generic'] + units['Branded']) * 100
print(units.round(1))

overall = df.groupby('GenericStatus')[cols].sum()
overall['MarginPct'] = overall['GrossProfit'] / overall['NetRevenueINR'] * 100
print(overall.round(1))      # Generic margin 47.0%, Branded 21.8%

um = df.pivot_table(index='Month', columns='GenericStatus', values='UnitsSold', aggfunc='sum')
um['GenericSharePct'] = um['Generic'] / (um['Generic'] + um['Branded']) * 100
print(um.round(1))           # Sep 46.1% ... Aug 59.6%

#%% 7. Chart 4: margin by category (generic vs branded)
mp = gvb['MarginPct'].unstack()
mp['gap'] = mp['Generic'] - mp['Branded']
mp = mp.sort_values('gap', ascending=False)
x = np.arange(len(mp)); w = 0.38
fig, ax = plt.subplots(figsize=(9, 4.4))
b1 = ax.bar(x - w/2, mp['Generic'], w, color=PALETTE[2], label='Generic')
b2 = ax.bar(x + w/2, mp['Branded'], w, color=PALETTE[0], label='Branded')
ax.bar_label(b1, fmt='%.0f%%', fontsize=8); ax.bar_label(b2, fmt='%.0f%%', fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(mp.index, rotation=30, ha='right')
ax.set_ylabel('Margin (%)'); ax.set_ylim(0, 65)
ax.set_title('Generic medicines keep about 47% of every rupee, branded ones only 22%')
ax.legend(frameon=False)
plt.tight_layout()
fig.savefig('chart4_margin_generic_branded.png', dpi=160)
plt.show()

#%% 8. Chart 5: generic share of units by month
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(um.index, um['GenericSharePct'], marker='o', color=PALETTE[2], linewidth=2.5)
ax.set_ylim(0, 100); ax.set_ylabel('Generic share of units (%)')
ax.set_title('Generic medicines grew from 46% to 60% of units sold')
plt.xticks(rotation=45)
plt.tight_layout()
fig.savefig('chart5_generic_share.png', dpi=160)
plt.show()

#%% 9. Top 5 medicines by net revenue (molecule level)
top = df.pivot_table(index='Molecule', columns='GenericStatus', values='NetRevenueINR', aggfunc='sum')
top['NetRevenue'] = top['Branded'] + top['Generic']
top['BrandedSharePct'] = top['Branded'] / top['NetRevenue'] * 100
top['UnitsSold'] = df.groupby('Molecule')['UnitsSold'].sum()
top = top.sort_values('NetRevenue', ascending=False)
print(top.head(5).round(1))
print('All 24 medicines add up to:', top['NetRevenue'].sum().round(0))            # 732,219
print('Top 5 share of revenue:', f"{top['NetRevenue'].head(5).sum() / top['NetRevenue'].sum():.1%}")   # 39.7%

#%% 10. Chart 6: top 5, branded and generic parts
t5 = top.head(5)[::-1]
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(t5.index, t5['Branded'], color=PALETTE[0], label='Branded')
ax.barh(t5.index, t5['Generic'], left=t5['Branded'], color=PALETTE[2], label='Generic')
for i, (_, r) in enumerate(t5.iterrows()):
    ax.text(r['NetRevenue'] + 800, i, f"Rs {r['NetRevenue']:,.0f} ({r['BrandedSharePct']:.0f}% branded)", va='center', fontsize=8)
ax.set_xlim(0, t5['NetRevenue'].max() * 1.5)
ax.set_xlabel('Net revenue, Sep 2025 to Aug 2026 (INR)')
ax.set_title('Five medicines bring in 40% of revenue, and most of it is branded')
ax.legend(frameon=False, loc='lower right')
plt.tight_layout()
fig.savefig('chart6_top5.png', dpi=160)
plt.show()

#%% 11. Numbers for the recommendations
ah = monthly['Antihistamines']
print('Antihistamines Mar-Apr avg vs year avg:', ah.loc[['2026-03', '2026-04']].mean().round(0), ah.mean().round(0))   # 7,459 vs 5,286 (+41%)
lip = monthly['Lipid-lowering']
print('Lipid-lowering avg Sep-Oct vs Nov-Aug:', lip.iloc[:2].mean().round(0), lip.iloc[2:].mean().round(0))           # 7,518 vs 13,599
print('Lipid-lowering share of revenue:', f"{lip.sum() / monthly.sum().sum():.1%}")                                   # 20.6%
vit = monthly['Vitamins & supplements']
print('Vitamins Sep-Feb vs Mar-Aug:', vit.iloc[:6].sum().round(0), vit.iloc[6:].sum().round(0))                       # 38,820 vs 30,299
p = df[df['Molecule'] == 'Pantoprazole'].groupby('GenericStatus')[cols].sum()
p['MarginPct'] = p['GrossProfit'] / p['NetRevenueINR'] * 100
p['ProfitPerUnit'] = p['GrossProfit'] / p['UnitsSold']
print(p.round(1))                                                                                                      # margin 21.0 vs 48.9; per unit 31.4 vs 14.2
print('Baner share of revenue:', f"{df.loc[df['StoreLocation'] == 'Baner, Pune', 'NetRevenueINR'].sum() / df['NetRevenueINR'].sum():.1%}")   # 11.8%

#%% 12. Save helper table for Power BI
rows = []
for m in monthly.index:
    for c in monthly.columns:
        rows.append({'Month': m, 'Category': c, 'NetRevenue': round(monthly.loc[m, c], 2),
                     'GrowthPct': None if pd.isna(growth.loc[m, c]) else round(growth.loc[m, c], 1),
                     'NetRevenueFourStores': round(lfl.loc[m, c], 2),
                     'GrowthPctFourStores': None if pd.isna(lfl_growth.loc[m, c]) else round(lfl_growth.loc[m, c], 1)})
pd.DataFrame(rows).to_csv('monthly_category.csv', index=False)
print('saved monthly_category.csv')
