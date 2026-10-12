# What Makes Movies Popular?

Final project for **CSC17104 – Programming for Data Science**, Faculty of Information Technology, University of Science, VNU-HCM (fit@hcmus).

We run a complete, reproducible data science workflow on a public movie dataset: collecting and documenting the data, exploring and cleaning it, formulating questions, and answering them with analysis, visualisation and machine learning. The central theme is **what drives a movie's popularity, audience rating and box-office performance**: genre, budget, language, runtime, release period, production company and more.

Tools: Python, NumPy, pandas, Matplotlib, scikit-learn, Jupyter, Conda, Git & GitHub.

## Team

| Student ID | Full name | Role |
|---|---|---|
| 24120238 | Phạm Anh Tuấn | Team lead |
| 24120236 | Bùi Đặng Khả Tuân | Member |
| 24120164 | Nguyễn Thế Anh | Member |

### Question ownership and task breakdown

The course requires **2 × n questions** (n = 3 members → 6 questions), one owner per question, two questions per member, and at least one question answered with a machine learning model. The questions are not finalised yet; this table will be filled in as the group agrees on them.

| # | Question | Owner | Type |
|---|---|---|---|
| 1 | _TBD_ | Phạm Anh Tuấn | _TBD_ |
| 2 | _TBD_ | Phạm Anh Tuấn | _TBD_ |
| 3 | _TBD_ | Bùi Đặng Khả Tuân | _TBD_ |
| 4 | _TBD_ | Bùi Đặng Khả Tuân | _TBD_ |
| 5 | _TBD_ | Nguyễn Thế Anh | _TBD_ |
| 6 | _TBD_ | Nguyễn Thế Anh | _TBD_ |

## Dataset

**9500+ Popular Movies TMDB**, published on Kaggle by the account `tushargoel04`.

- Kaggle page: https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb
- Declared origin: TMDB (The Movie Database), https://www.themoviedb.org/
- License shown on Kaggle: **CC BY-NC-SA 4.0** (non-commercial use only; attribution and ShareAlike apply)
- Local file: `9616 UNIQUE IMDB.csv` (the name is misleading: the data comes from TMDB, not IMDb, and it holds 9,961 distinct movie ids, not 9,616)

Provenance, licensing caveats and what could not be verified (original author, collection method, collection date) are documented in [DATA_SOURCES.md](DATA_SOURCES.md). In short, the collection method is **not published** by the uploader, so we describe it as "unverified" and do not claim API access or scraping.

### Shape and structure

- **83,739 rows × 14 columns**, covering **9,961 distinct movies** (`id`), released between **1920 and 2023**.
- The file is in **long format**: for almost every movie (9,942 of 9,961) there is one row per *(genre, production company)* combination. 8,122 movies have more than one genre, so a movie appears up to 105 times with every other column repeated. Analyses must deduplicate to one row per movie, or aggregate deliberately, before computing any statistic.
- 61 rows are exact duplicates of another row.

| Column | Description |
|---|---|
| `id` | TMDB movie id |
| `title` | Movie title |
| `release_date` | Release date and time, format `dd-mm-YYYY HH:MM` |
| `genres` | A single genre label per row (e.g. Drama, Action, Comedy) |
| `original_language` | Original language, as a name (e.g. English, Japanese) |
| `vote_average` | Mean audience rating, 0–10 |
| `vote_count` | Number of votes behind `vote_average` |
| `popularity` | TMDB popularity score (a snapshot, not a stable measure) |
| `overview` | Plot summary (free text) |
| `budget` | Production budget in USD |
| `production_companies` | A single production company per row |
| `revenue` | Box-office revenue in USD |
| `runtime` | Duration in minutes |
| `tagline` | Marketing tagline (free text) |

### Known data quality issues

Found in a first inspection; the full treatment belongs in `notebooks/01_collection_exploration.ipynb`.

- **Zero used as "missing"**: of the 9,961 movies, 4,828 have `budget = 0`, 4,537 have `revenue = 0` and 147 have `runtime = 0`. These are unknown values, not real zeros, and must be handled explicitly rather than averaged in. Money columns span a very wide range (revenue up to about 2.9 billion USD), so they are heavily right-skewed.
- **Rating without votes**: 212 movies have `vote_count = 0`, and 214 have `vote_average = 0`, so their rating carries no information.
- **Text placeholders instead of empty cells**: `overview` contains `Not provided` and `tagline` contains `No Tagline` (17,261 rows).
- **Language skew**: English dominates (7,201 of 9,961 movies), followed by Japanese (716), Korean (394), Spanish (355) and French (298).
- **Popularity is a snapshot**: the minimum `popularity` is about 7.4, which reflects how the "popular" list was selected, so the data is not a random sample of all films.
- **Scope**: the Kaggle description mentions TV shows as well as movies; the scope we use will be stated from the actual file.

### Related public work

According to the check recorded in [DATA_SOURCES.md](DATA_SOURCES.md) (2026-10-12), the Kaggle page lists **0 public notebooks** for this dataset. We will re-check before submission, and any notebook we find that touches our questions will be listed here with an explanation of how ours differ.

## Questions

_To be completed once the six questions are agreed._ Each question will state the question itself, its motivation (who cares and which decision it informs), and which depth criteria it covers (combining data, reshaping and time, derived variables, controlling for a confounder, quantifying uncertainty, robustness check). At least one will be a machine learning question with a time- or group-aware split, a trivial baseline, two or more models inside a scikit-learn `Pipeline`, cross-validation on the training set only, error analysis and model interpretation.

## Key findings

_To be completed after the analysis._

## Repository structure

Target layout (follows the course requirements; items marked with ⏳ are not created yet):

```
what-makes-movies-popular/
├── README.md
├── DATA_SOURCES.md              # dataset provenance, license and caveats
├── Project-Description.pdf      # course assignment brief
├── LICENSE
├── environment.yml              # ⏳ Conda environment
├── LLM_USAGE.md                 # ⏳ record of LLM tool usage
├── data/
│   ├── raw/                     # ⏳ original CSV (not committed)
│   └── processed/               # ⏳ cleaned data (not committed)
├── src/                         # ⏳ reusable Python modules
├── notebooks/
│   ├── 01_collection_exploration.ipynb   # ⏳
│   ├── 02_analysis.ipynb                 # ⏳
│   └── 03_ml_question.ipynb              # ⏳
└── slides.pdf                   # ⏳
```

## How to run

> The environment file and notebooks are not in the repository yet; these steps describe the intended workflow and will be confirmed when they are added.

1. **Clone the repository**
   ```bash
   git clone https://github.com/ahtuan171/what-makes-movies-popular.git
   cd what-makes-movies-popular
   ```
2. **Create the environment**
   ```bash
   conda env create -f environment.yml
   conda activate what-makes-movies-popular
   ```
3. **Download the data.** Data files are large and are *not* committed (see `.gitignore`). Download the CSV from the [Kaggle page](https://www.kaggle.com/datasets/tushargoel04/9500plus-popular-movies-tmdb) and place it in `data/raw/`.
4. **Run the notebooks in order** (`jupyter lab`): `01_collection_exploration` → `02_analysis` → `03_ml_question`.

## Academic integrity and use of LLMs

LLM tools may be used only as a tutor (explaining concepts, errors and library functions), not to write the analysis. Each significant use is recorded in `LLM_USAGE.md`. Every member must be able to explain every line of the submission.

## License and attribution

- Project code and documents: [MIT License](LICENSE).
- Data: © its original creators. The dataset is shown on Kaggle under CC BY-NC-SA 4.0 and is declared to come from TMDB; it is used here for non-commercial, educational purposes only. This product uses the TMDB data declared by the dataset's uploader but is not endorsed or certified by TMDB. See [DATA_SOURCES.md](DATA_SOURCES.md) for details and caveats.
