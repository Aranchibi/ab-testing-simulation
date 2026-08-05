# A/B Testing Simulation — Checkout Page Redesign

A simulated A/B test on an e-commerce checkout redesign, built to practice
the statistical inference workflow used in real experimentation teams:
power analysis, hypothesis testing, confidence intervals, and two of the
most common pitfalls (multiple comparisons and peeking).

## Why this project

Most portfolio projects jump straight to a p-value. This one is built the
other way around: sample size is decided *before* generating any data
(via a power analysis), and the notebook includes a small simulation
showing *why* that discipline matters — checking results daily and
stopping early inflates the false-positive rate from ~5% to ~24% in a
1,000-run simulation, even when there is truly no effect.

## What's inside

- `generate_data.py` — simulates event-level data for two groups (A:
  control, B: treatment) with a known ground-truth conversion lift, sized
  according to the power analysis in the notebook.
- `notebooks/ab_test_analysis.ipynb` — the full analysis:
  1. Minimum detectable effect & power analysis (sample size decided up front)
  2. EDA
  3. Sample Ratio Mismatch (SRM) sanity check
  4. Primary metric: two-proportion z-test + 95% CI for the uplift
  5. Secondary metric + Benjamini-Hochberg (FDR) correction for multiple comparisons
  6. Simulation: false-positive inflation from "peeking" at results daily
  7. Conclusion & recommendation

## Results (this run)

| | Control (A) | Treatment (B) |
|---|---|---|
| Conversion rate | 10.17% | 11.94% |
| n | 3,835 | 3,835 |

- Uplift: **+1.77pp**, 95% CI **[0.37%, 3.18%]**, p = 0.0133 → statistically significant.
- Secondary metric (AOV) not significant after FDR correction — not reported as a second "win".
- False positive rate with daily peeking: **24.3%** vs **4.0%** with a single fixed-sample check.

## Run it yourself

```bash
pip install -r requirements.txt
python generate_data.py
jupyter notebook notebooks/ab_test_analysis.ipynb
```

## Stack

Python, pandas, NumPy, SciPy, statsmodels, seaborn/matplotlib.
