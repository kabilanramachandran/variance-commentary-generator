# Results — Budget Variance Commentary Generator (Rule-Based Drafting Sample)

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Lines reviewed:** 10
- **Total budget (AED):** 5805043.87
- **Total actual (AED):** 6506757.47
- **Total variance (AED):** 701713.6
- **Total variance %:** 12.09
- **RED lines (|variance| >= 10%):** 8
- **AMBER lines (5-10%):** 1
- **Largest adverse line:** Salaries
- **Largest adverse variance %:** -14.26
- **Largest favourable line:** Marketing
- **Largest favourable variance %:** 26.37

## Interpretation

- Auto-generated commentary (sample wording, human review required before reporting):
- Marketing: actual AED 917,392 vs budget AED 725,936 (+26.4%, above budget, RED). Owner to confirm driver: price, volume, timing or one-off.
- Utilities: actual AED 875,982 vs budget AED 702,967 (+24.6%, above budget, RED). Owner to confirm driver: price, volume, timing or one-off.
- Revenue: actual AED 717,522 vs budget AED 576,256 (+24.5%, above budget, RED). Owner to confirm driver: price, volume, timing or one-off.
- Rent: actual AED 133,727 vs budget AED 110,072 (+21.5%, above budget, RED). Owner to confirm driver: price, volume, timing or one-off.
- RAG thresholds: GREEN <5%, AMBER 5-10%, RED >=10% absolute variance.

Full detail: `outputs/summary.csv`.
