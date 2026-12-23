# Pharmacy Drug Analysis Dashboard (Workora Healthcare & Pharmacy Data Analytics — Task 3)

End-to-end pharmacy sales, margin, generic-vs-branded mix, and stock-planning analysis on **5,451 sales lines across 5 stores** (Sep 2025 – Aug 2026) using **Python** (`pandas`, `matplotlib`) and a **multi-page Power BI report**.

## Key Metrics
- **Net Revenue:** ₹7,32,219
- **Gross Profit:** ₹2,15,944 (29.5% margin)
- **Baner Store Share:** 11.8% of annual revenue
- **Like-for-Like Growth (Sep → Aug):** All five stores **+14.8%** vs four older stores **-0.9%**
- **Generic vs Branded Margin:** Generics keep **47.0%** of revenue vs **21.8%** for branded (generic unit share grew from **46%** to **60%**)
- **Top 5 Molecules Share:** **39.7%** of revenue (₹2,90,359 across Telmisartan, Rosuvastatin, Pantoprazole, Atorvastatin, and Teneligliptin)

## Key Findings
- **Growth source:** Without the new Baner store (opened Nov 2025), monthly sales were essentially flat (-0.9%).
- **Category dynamics:** Lipid-lowering medicines jumped in November and stayed high all year (20.6% of revenue); single-month swings are wide, so evaluate categories annually.
- **Margin vs volume:** Generics deliver higher percentage margins (43.6%–51.3% across categories), while branded medicines remain heavy in top molecules (e.g., Pantoprazole 84% branded).
- **Actionable stock levers:** Prep antihistamines before March–April (+41% vs annual average), protect top-5 molecule stock levels, expand generic substitution starting with Pantoprazole, and plan reorders on like-for-like store demand.

## Repository Structure
- `task3_pharmacy.py` — Data validation, monthly/like-for-like growth calculations, margin & molecule summaries, and chart exports
- `monthly_category.csv` — Helper table exported for Power BI (`Month`, `Category`, `NetRevenue`, `GrowthPct`, four-store equivalents)
- `Pharmacy Drug Analysis Dashboard.pdf` — Exported Power BI report (`Sales Analysis`, `Drug Performance`, `Inventory Overview`, etc.)

## Limitations
- One year of data (cannot confirm multi-year seasonality).
- Five stores only, with Baner opening mid-period (15 Nov 2025).
- No stock-on-hand or lost-sales records in the dataset.
- Simulated practice dataset (`PHARMACY_SALES_SEP2025_AUG2026.CSV`).
