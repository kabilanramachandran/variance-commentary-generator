# Budget Variance Commentary Generator (Rule-Based Drafting Sample)

**RAG-rated variance table plus draft commentary sentences for owner review — rule-based draft wording, human-approved.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: FP&A & Forecasting · Tools: Python, pandas

![Budget Variance Commentary Generator (Rule-Based Drafting Sample) — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Budget Variance Commentary Generator (Rule-Based Drafting Sample) — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Sample-run outcomes

| Metric | Sample value |
|---|---:|
| Lines reviewed | 10 |
| Total budget (AED) | 5,805,044 |
| Total actual (AED) | 6,506,757 |
| Total variance (AED) | 701,714 |
| Total variance % | 12.09% |
| RED lines (|variance| >= 10%) | 8 |

> **Insight:** Marketing: actual AED 917,392 vs budget AED 725,936 (+26.4%, above budget, RED). Owner to confirm driver: price, volume, timing or one-off.

## Context
Month-end variance commentary is repetitive, late and inconsistent in tone and thresholds.

## How the analysis runs
1. Compare actual with budget line by line.
2. Apply RAG thresholds at 5% and 10%.
3. Draft commentary for the largest variances for owner confirmation.

## What you can hire me to build
This project demonstrates rolling forecasts, driver-based budgets and scenario models — and a forecast your board can challenge line by line, not a spreadsheet that only balances. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

If your close, forecast or reporting needs this treatment, talk to me via **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python variance_commentary_generator.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (10 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `variance_commentary_generator.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Built to show method, not to run a live ledger: connect real ERP extracts, add approvals and access control before operational use.

---
Related projects: [rolling-forecast-13-week-cashflow](https://github.com/kabilanramachandran/rolling-forecast-13-week-cashflow) · [scenario-planning-revenue-sensitivity](https://github.com/kabilanramachandran/scenario-planning-revenue-sensitivity)
