# Budget Variance Commentary Generator (Sample AI-Assisted)

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** FP&A & Forecasting · **Tools:** Python, pandas

## Problem
Month-end variance commentary is repetitive, late and inconsistent in tone and thresholds.

## What this project does
RAG-rated variance table plus draft commentary sentences for owner review — sample AI-assisted wording, human-approved.

## Method
1. Compare actual with budget line by line.
2. Apply RAG thresholds at 5% and 10%.
3. Draft commentary for the largest variances for owner confirmation.

## How to run
```bash
pip install -r requirements.txt
python variance_commentary_generator.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (10 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `variance_commentary_generator.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Lines reviewed: 10
- Total budget (AED): 5805043.87
- Total actual (AED): 6506757.47
- Total variance (AED): 701713.6
- Total variance %: 12.09
- RED lines (|variance| >= 10%): 8

Full results: `outputs/results.md`.
