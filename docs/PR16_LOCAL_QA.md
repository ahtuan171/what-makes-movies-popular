# PR #16 Local QA Report

**Repository:** `ahtuan171/what-makes-movies-popular`
**PR:** #16, `feat/q3-q1-finances` into `main`
**QA date:** 2026-11-19
**Latest verified commit:** `7f01a34f9b036f627d3071c0312363f4a54a7edd`

## Environment

- Conda environment: `movie_ds-env`; Python 3.15.0.
- Package versions from the explicit environment interpreter: NumPy 2.5.4, pandas 3.0.6, SciPy 1.18.1, scikit-learn 1.9.1, Matplotlib 3.11.2, Seaborn 0.13.2, JupyterLab 4.6.4 and ipykernel 7.4.0. These match `environment.yml`.
- Dataset source: the local raw CSV `data/raw/9616 UNIQUE IMDB.csv`, declared in project documentation as the Kaggle 9500+ Popular Movies TMDB dataset. Raw file: 35 MB, 83,739 input rows and 14 columns.
- The existing official processed file `data/processed/movies.csv` is 4.8 MB. Its cleaning report records 9,961 movies, 83,678 long rows and 61 exact duplicates removed. The processed file was present, so the cleaning pipeline did not need to be rerun.
- Raw and processed datasets remain ignored and untracked; no data files were staged.

Commands/checks used:

```text
git status --short --branch
git fetch origin main feat/q3-q1-finances
git merge --ff-only origin/feat/q3-q1-finances
git merge --no-ff origin/main
jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=movie_ds-env --ExecutePreprocessor.timeout=1800 --output <temporary-copy>.ipynb --output-dir /tmp/pr16-q1-q3-qa notebooks/02_analysis_q3_q1.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=movie_ds-env --ExecutePreprocessor.timeout=1800 notebooks/02_analysis_q3_q1.ipynb
git push origin feat/q3-q1-finances
```

The notebook was also executed in fresh in-memory copies with the working directory explicitly set to the repository root and to `notebooks/`; both configurations passed.

## Notebook Execution

- Target: `notebooks/02_analysis_q3_q1.ipynb`.
- Code cells: 13 expected, 13 executed in sequence; all 13 have saved outputs, including plots.
- Failed cells and saved tracebacks: 0.
- Final output metadata and notebook schema validate. The original notebook contains the final successful run.
- Relative CSV paths work from both the repository root and notebook directory.
- One non-fatal Matplotlib font fallback was emitted: DejaVu Sans semibold was unavailable and Matplotlib used weight 700. Plots rendered. The kernel launcher also logs that its local TCP transport is unencrypted; this did not affect analysis output and is a local Jupyter transport notice.
- No additional dependencies were introduced.

## Q3 Results

- Total movies: **9,961**. Valid budget: 5,133; valid revenue: 5,424; both valid: **4,487** (**45.05%**). Complete-case filtering excludes 5,474 (**54.95%**).
- English share changes from **72.29%** (7,201/9,961) in the full dataset to **90.97%** (4,082/4,487) among complete cases. Japanese complete-case coverage is 62/716 (**8.66%**); Korean is 43/394 (**10.91%**).
- Coverage varies by release decade: 1980 **63.80%**, 1990 **65.00%**, 2000 **67.24%**, 2010 **46.87%**, and 2020 **12.73%**. The 2020 decade contains 316 complete cases out of 2,483 movies; its share of the sample falls from 24.93% before filtering to 7.04% after.
- Mann–Whitney U compares popularity distributions/ranks between complete and financially incomplete groups: n = 4,487 and 5,474; medians **19.10** and **16.39**; U = **14,521,697**; p = **1.7085e-55**; rank-biserial effect size **0.182**. The p-value is not used to identify the missingness mechanism.
- Observed coverage and popularity associations are inconsistent with a simple MCAR assumption, but the available observed data do not distinguish MAR from MNAR. Complete-case filtering may introduce selection bias. COVID-19, streaming, financial reporting practices and survivorship are explicitly hypotheses or limitations, not findings established by these variables; English is not treated as equivalent to Hollywood.

## Q1 Results

### Budget and Revenue

- Complete-case sample: **4,487 movies**.
- Pearson correlation between `log10(budget)` and `log10(revenue)`: **r = 0.641**; Spearman on the original variables: **rho = 0.675**. Both p-values are below 0.001 (SciPy's displayed value underflows to `0.000e+00`, not an exact probability of zero).
- Regression is descriptive OLS of log10 revenue on log10 budget, genre indicators and era indicators, with one row per movie. In-sample R2 = **0.446** and `log_budget` coefficient = **0.876**. Selected genre coefficients are Horror +0.070, Comedy +0.069, Adventure +0.082, Science Fiction -0.093 and Drama -0.059, conditional on included variables/reference categories. These are point estimates; this notebook does not compute regression coefficient confidence intervals or identify causal genre effects.

### Approximate ROI and Stratification

- Definitions are consistent: `approx_roi = (revenue - budget) / budget`; `revenue / budget` is the revenue-to-budget multiplier. Thus a 2.5x multiplier corresponds to approximate ROI 1.5 (150%). Neither statistic is net accounting profit.
- Overall median approximate ROI = **1.54** (154%); median revenue/budget = **2.54x**. The mean approximate ROI is 8.69 and is sensitive to extreme values.
- Pooled genre medians of approximate ROI include Music 1.95 (n=119), Romance 1.91 (n=679), Comedy 1.78 (n=1,459) and Animation 1.77 (n=384). The corresponding revenue/budget multipliers are 2.95x, 2.91x, 2.78x and 2.77x. Genre groups overlap; their Bootstrap 95% CIs describe within-group uncertainty and are not pairwise tests. Multiple subgroup comparisons are exploratory and not adjusted.
- Genre-by-era median approximate ROI examples with n >= 20 include Romance 1.89 (n=218) versus Science Fiction 0.71 (n=154) in 2000-2009, and Horror 2.23 (n=206) versus Adventure 1.67 (n=395) in 2010-2019. The pattern varies by period; these descriptive differences do not establish statistical significance or eliminate unmeasured confounding. The notebook reports the cell counts and applies the stated minimum n=20 interpretation threshold.
- Budget tiers show, for example, low-tier Comedy 3.26 (n=408) and Romance 2.85 (n=246), and high-tier Animation 1.86 (n=189) and Adventure 1.60 (n=547). These remain descriptive multi-label comparisons.
- Era-level coverage is included with the financial summaries: Pre-1980 296/615 (**48.13%**) and 2020+ 316/2,483 (**12.73%**). Their median multipliers are 6.00x and 1.14x, respectively. Pre-1980 and 2020+ results are interpreted with these sample/coverage limitations. USD amounts are nominal and not inflation-adjusted.
- The 2.0x-2.5x multiplier line is labeled as an illustrative scenario only, not a universal or authoritative break-even threshold. No movie or genre is declared profitable/unprofitable from this reference. The data omit relevant costs and revenue sharing.

### Sensitivity to Budgets Below USD 10,000

- The sensitivity scenario excludes seven observations, reducing n from 4,487 to 4,480; it does not assert those records are errors.
- Overall median approximate ROI remains **1.54**; mean changes from **8.69** to **4.98**.
- Among the 17 genres meeting n >= 30 in both samples, median-ROI rank positions are unchanged; the largest median shift is approximately 0.009 (Horror), followed by 0.006 (Comedy).
- The descriptive regression is refit on the trimmed sample. `log_budget` changes from 0.8756 to 0.8848; R2 changes from 0.4459 to 0.4217 as the sample and target distribution change. R2 is explicitly not treated as an out-of-sample comparison. The conclusion is limited to stability of the median/rank results and key coefficients for this sensitivity scenario.

## Scientific Review

- Replaced the erroneous genre-by-era claim of “significantly higher” and “proves” with examples from executed cells and an explicit descriptive/no-pairwise-test limitation.
- Corrected stale pooled correlations (previous Markdown values 0.668/0.655; executed values 0.641/0.675) and the stale Pre-1980 sample count (actual 296 complete cases, not 140).
- Separated the multiplier from approximate ROI in code output, chart labels and conclusions; removed unsupported industry cost percentages and made 2.0x-2.5x an illustrative reference only.
- Updated Q3 missingness wording, Mann–Whitney interpretation and contextual explanations; made Q3 plot sample labels dynamic.
- Added genre-ranking and multivariable-regression sensitivity results. Regression R2 changes with the filtered sample; no blanket claim that every result is invariant is made.
- Remaining limitations are explicit: non-random selected dataset, missing financial records, multi-label overlapping groups, multiple exploratory comparisons, nominal USD, sparse/low-coverage periods, no regression coefficient CIs, and no causal or population-wide inference.

## Integration

- Latest `origin/main` (`77e7788e`) was merged into the PR branch in merge commit `b150be3`; `origin/main` is an ancestor of the final branch, with zero commits behind.
- The only merge conflict was `LLM_USAGE.md`; it was resolved by retaining the consolidated main Q2-Q6 content and adding Q1/Q3 notes.
- `notebooks/01_collection_exploration.ipynb` is byte-for-byte identical to latest `main` and is not in the PR diff.
- README retains the Q1-Q6 ownership table; Q2 is identified as research design only; Q4/Q5/Q6 content and the merged Q2/Q4 and Q5/Q6 notebooks/docs remain from main.
- No conflict markers or dataset files are included. Current files changed relative to main are `LLM_USAGE.md` and `notebooks/02_analysis_q3_q1.ipynb`; this report is also added for PR review.
- The analysis commit `7f01a34f9b036f627d3071c0312363f4a54a7edd` and this QA report are pushed to PR #16; the branch remains open against `main`. At the latest check after the report push, GitHub returned `mergeable: UNKNOWN` and `mergeStateStatus: UNKNOWN` while recalculating the updated head. `origin/main` remains an ancestor and there are no local conflicts. GitHub reports no CI checks on this branch; local full-notebook verification passed.

## Final Verdict

**READY WITH MINOR NOTES**

Local notebook, data, interpretation, integration, and push checks passed. The only remaining note is that GitHub has not yet refreshed mergeability for the latest QA-report commit; the branch contains current `main` and has no local conflicts. The non-fatal font fallback and absence of automated CI checks are documented. Scientific limitations remain explicit. The PR is not merged.
