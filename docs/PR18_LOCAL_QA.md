# PR #18 Local QA Report

**Repository:** `ahtuan171/what-makes-movies-popular`
**Branch:** `feat/notebook02-Q2-Q4`
**Pull request:** #18, open, targeting `main`
**QA date:** 2026-11-19

## 1. Environment

- Conda environment: `movie_ds-env`
- Python: 3.15.0
- Pinned project packages present in the notebook kernel: JupyterLab 4.6.4, ipykernel 7.4.0, NumPy 2.5.4, pandas 3.0.6, SciPy 1.18.1, scikit-learn 1.9.1, Matplotlib 3.11.2, Seaborn 0.13.2. These match `environment.yml`.
- Source: `data/raw/9616 UNIQUE IMDB.csv`, the project CSV sourced from the Kaggle 9500+ Popular Movies TMDB dataset; 83,739 input rows and 14 columns (35 MB on disk).
- Processed data: `data/processed/movies.csv`, 9,961 unique movies and 14 columns (4.8 MB). The cleaning report records 61 exact duplicate rows removed and 83,678 rows in `movies_long.csv`.
- The processed CSV already existed and matched the official cleaning report, so `python src/cleaning.py` was not rerun. Raw and processed data remain ignored by Git; no dataset was staged or committed.

Commands/checks used:

```text
git status --short --branch
git fetch origin
git merge --ff-only origin/feat/notebook02-Q2-Q4
conda env list
jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=movie_ds-env --ExecutePreprocessor.timeout=1800 --output <temporary-output>.ipynb --output-dir /tmp/pr18-q2-q4-qa notebooks/02_analysis_Q2_Q4.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=movie_ds-env --ExecutePreprocessor.timeout=1800 notebooks/02_analysis_Q2_Q4.ipynb
git diff --check
```

Additional fresh-kernel executions used `ExecutePreprocessor` with `resources.metadata.path` set separately to the repository root and `notebooks/`; both path configurations passed.

## 2. Execution Results

- Notebook: `notebooks/02_analysis_Q2_Q4.ipynb`
- Code cells: 21 expected, 21 executed in order (execution counts 1-21), 21 with outputs.
- Failed cells: 0. Saved error/traceback outputs: 0. Undefined-variable or prior-session dependency failures: none observed.
- Restart-and-Run-All equivalent: passed in a fresh `movie_ds-env` kernel. The final successful outputs are saved in the original notebook.
- Cell-output warnings: none. The kernel launcher logged a TCP-without-encryption warning; it did not affect execution or results. This is a local kernel transport warning, not a notebook/data warning; use the kernel only in a trusted local environment.
- Relative data paths work with both repository-root and notebook-directory working paths.

## 3. Q4 Verification

### Sample and correlations

- Dataset: 9,961 unique movies.
- Q4 filtering: 147 removed for missing/invalid runtime and 149 removed for zero/missing votes; final sample: 9,665 movies.
- Pearson correlation: `r = 0.2622` (`p = 1.179e-151`).
- Spearman correlation: `rho = 0.3007` (`p = 3.991e-201`).
- Overall Spearman Bootstrap percentile 95% CI: `[0.2823, 0.3193]`, from 1,000 valid resamples.

### Adjusted and nonlinear models

The feature matrix is constructed row-for-row from `df_q4`: runtime, genre indicators, release-decade indicators, and `log1p(vote_count)`. The target is `vote_average` from the same frame and order. The Q4 sample has unique movie IDs, and each fitted model uses 9,665 movie-level observations; genre indicators are multi-label and do not duplicate movie rows.

| Model / scenario | N | Runtime estimate (points per 10 min) | In-sample R2 | In-sample RMSE |
|---|---:|---:|---:|---:|
| Linear adjusted, includes `log1p(vote_count)` | 9,665 | 0.0678 (Bootstrap 95% CI 0.0593-0.0775) | 0.3734 | 0.7810 |
| Quadratic adjusted, includes `log1p(vote_count)` | 9,665 | slope at 100 min: 0.0622 | 0.3757 | 0.7796 |
| Linear adjusted, excludes `log1p(vote_count)` | 9,665 | 0.1322 | 0.2281 | 0.8669 |

Adding the quadratic term changes R2 by only `0.0023`; all reported R2/RMSE values are in-sample and do not establish out-of-sample predictive performance. The runtime estimate differs when `log1p(vote_count)` is excluded, so these are distinct conditional associations, not causal estimates.

Residual means vary across runtime groups. For example, at runtime <=60 minutes (`n=335`), the mean linear-model residual is 0.3843 and the quadratic-model residual is 0.2624; at 121-150 minutes (`n=1,383`) they are 0.0976 and 0.0987. Residual spread also varies by group. These are descriptive diagnostics, not formal tests of model assumptions.

### Interpretation review

- Conclusions consistently describe association, not causation.
- Runtime sensitivity and the small quadratic in-sample improvement are reported without claiming better generalization.
- Genre groups overlap because movies can have multiple genres. Subgroup comparisons are exploratory, multiple comparisons are not corrected, and no direct between-correlation tests are claimed.
- `vote_count` is discussed as an observed post-release variable related to exposure, age, and self-selection into voting; it is not presented as a TMDB rating weight or as a guaranteed confounder adjustment.
- Bootstrap intervals describe resampling variability within this dataset; they do not correct model misspecification or guarantee generalization to all movies.

## 4. Q2 Verification

Q2 remains a research design only. No model was trained, no Notebook 03 work was performed, and the notebook does not claim that the ML question is complete.

### Split and target

| Split | Movies | High-popularity movies | Positive rate |
|---|---:|---:|---:|
| Development, release year < 2018 | 6,543 | 1,636 | 25.00% |
| Holdout, 2018-2023 | 3,418 | 1,351 | 39.53% |

The P75 threshold is `24.036`, calculated from development only. The same cutoff labels development, every proposed validation fold, and holdout. Holdout labels do not influence threshold selection. The higher holdout prevalence is reported as cohort/snapshot distribution shift, not interpreted as a causal effect.

### Missingness audit

Multi-label metadata is parsed without modifying the source CSV. The parser handles `NaN`, `None`, empty/whitespace strings, empty JSON arrays, placeholder-only arrays (including `Unspecified`), mixed placeholder and valid labels, valid genre lists, and company-name dictionaries. Notebook assertions cover these cases.

| Feature | Development missing | Holdout missing |
|---|---:|---:|
| `genres` | 32 | 30 |
| `original_language` | 0 | 0 |
| `release_date` | 0 | 0 |
| `budget` | 2,268 | 2,560 |
| `runtime` | 23 | 124 |
| `production_companies` | 195 | 363 |

The expected genre and production-company counts match the processed CSV. Missing budget/runtime values are treated as unavailable in the audit; no records were edited to force expected counts.

### Leakage and temporal validation design

- P75 uses development only and is fixed before folds and holdout.
- Holdout is reserved for final evaluation; there is no model/feature selection or holdout metric calculation in this notebook.
- Proposed expanding-window folds have disjoint train/validation years and non-overlapping validation windows: train through 2011 / validate 2012-2013; through 2013 / validate 2014-2015; through 2015 / validate 2016-2017. Every training and validation partition contains both classes.
- The notebook checks class presence and reports fold counts. Fold preprocessing, imputation, category vocabulary, and rare-category handling are design requirements for Notebook 03, not operations performed here; the design specifies fitting them on each training fold only.
- `revenue`, `vote_average`, `vote_count`, `popularity`, and `id` are excluded from candidate features as leakage/target/identifier risks. Text fields are deferred. Budget, runtime, and production companies are conditional candidates with availability and missingness limitations.
- The unknown TMDB snapshot date and selected-popular-movie sampling frame are explicit. The release-year split measures cohort stability, not real-time pre-release forecasting.

## 5. Repository Integration and Fixes

- PR branch was fast-forwarded from the clean local state to remote head `9ac972c1`; it contains current `origin/main` (zero commits behind), and PR #18 is open with base `main` and head `feat/notebook02-Q2-Q4`.
- Q5/Q6 proposal and notebook from merged PR #19 are present on `main` and remain intact. README ownership assigns two questions per member, marks Q2 as design-only, and preserves Q5/Q6 summaries.
- No conflict markers were found in the reviewed files. No raw or processed datasets are tracked.
- Files changed for this QA:
  - `notebooks/02_analysis_Q2_Q4.ipynb`: saved final execution outputs; expanded metadata-parser assertions; replaced pending review notes with verified Q4 model and Q2 audit results.
  - `README.md`: replaced the pending Q4 verification note with executed findings; retained Q2 design-only status and Q5/Q6 content.
  - `LLM_USAGE.md`: recorded the local verification and accurate Q2/Q4 status.
  - `docs/PR18_LOCAL_QA.md`: added this report.

## 6. Merge Readiness

**READY TO MERGE**

All required local checks passed: the final notebook executed completely in the declared environment, statistical and split references matched the real project data, Q2 leakage/CV limitations are explicit, and the branch is synchronized with current `main`. Remaining scientific limitations are documented: the dataset is selected, the TMDB snapshot date is unknown, the holdout prevalence differs, and the Q4 models are descriptive/in-sample. No local execution blockers remain. Final merge is intentionally not performed.