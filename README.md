# MTP: Technological Change and Skill Demand Shifts in India's White-Collar Occupations

Kunal Vardani (2022IMG-032), supervisor Prof. Manoj Patwardhan, ABV-IIITM Gwalior. Title as in Phase 1 (unchanged).

## Layout
- `src/naukri22k_event_study.py` pre/post Sept 2016 keyword-share comparison (Naukri 22K).
- `src/so_india_series.py` Stack Overflow survey, India technology use 2018-2025.
- `src/occupation_rules.py` rule-based occupation grouping pilot (v0, not yet scored).
- `results/` CSV outputs and the 50-title pilot sample. `report/` Phase 2 report (LaTeX + PDF).
- `docs/slides_outline.md` Phase 2 presentation outline.

## Data (not committed; download into `data/`)
- `li.csv`: HF xanderios/linkedin-job-postings (mirror, 33,246 rows, Aug-Nov 2023, ~no India rows).
- `naukri22k.csv`: HF jason1966/PromptCloudHQ_jobs-on-naukricom (22,000 rows, Nov 2015-Jan 2017).
- `so2018.csv`..`so2025.csv`: HF yeper/stack-overflow-developer-survey `survey_<year>.csv`.
Kaggle sets named in the proposal still need a Kaggle login. Mirrors may differ from Kaggle versions.

## Run
`python src/naukri22k_event_study.py && python src/so_india_series.py && python src/occupation_rules.py`

## Status
Descriptive pilot only. No causal claims. See report section "What remains".

## Kaggle data (added 6 Dec 2026)
`src/kaggle_2020_covid.py` reads the Kaggle originals (Naukri 2020, Indeed India 2020) from `/downloads/kg/` (kagglehub: `promptcloud/naukri-job-listing-dataset-2020`, `promptcloud/indeed-india-job-dataset`). Data files are not in the repo. Outputs: `results/covid_window_*.csv`, `results/skill_path_three_periods.csv`, `results/kaggle2020_profile.csv`.

## Final Phase 2 run (6 Dec 2026)
- `src/load_all.py` builds the panel; `src/v2_build.py PERIOD` and `src/v2_analysis.py` run the multi-period O1 to O5 analysis (results/v2_*.csv); `src/v2_figures.py` makes figures 10 to 12.
- Hand validation: results/validation_skill_precision.csv (324 sampled matches) and results/validation_occupation_mapping.csv (140 titles, two rounds).
- Felten-Raj-Seamans AI exposure data is public (GitHub AIOE-Data/AIOE); not redistributed here.
- Data files are not in the repository (licences). Cross-crawl comparisons are descriptive.
