# MTP: Technological Change and Skill Demand Shifts in India's White-Collar Occupations

Evidence from online job vacancies. Kunal Vardani (2022IMG-032), supervisor Prof. Manoj Patwardhan, ABV-IIITM Gwalior. MTP Phase 2 (due 7 Dec 2026). Title as in Phase 1 (unchanged).

## Status (6 Dec 2026): final Phase 2 set
- Report: `report/MTP_Phase2_Report_draft.pdf` (65 pages) and `.docx`.
- Slides: `report/MTP_Phase2_Slides.pdf` (24 slides) and `.pptx`.
- All numbers in them are computed by the scripts in this repo from real public data. Results are descriptive. COVID (Naukri) and ChatGPT-to-2025 survive multiple-testing correction but neither beats random skill sets, so no event effect is claimed; leadership and project-management changes depend on rule wording.
- Latest additions (report section 7.10, slides 18-19, Table 8.1): five free Kaggle files: Naukri Apr 2023, Jan 2024, Jun 2024 (+178,614 white-collar ads), Naukri May 2022 (22,333) and Monster India 2020-21 (10,306). Same-site COVID check on Monster (+3.33 pp, 94th percentile of random skill sets); no ChatGPT/5G effect (crawl mix differs, placebo shows it). The 2024 crawls are 75% software/IT, so only O1 inside software/IT is re-run on them; O2 and O3 cannot be.

## Objectives (from Phase 1 slides)
O1 rising/declining skills; O2 occupations ranked by skill change; O3 six technology events (GST, COVID, 5G, ChatGPT, ...) tested with a benchmark; O4 diffusion projections (leave-last-out backtest); O5 affected vs not affected.

## Data (not committed, licences; see report Chapter 5)
Kaggle/PromptCloud/riteshmn Naukri, Indeed, Monster and LinkedIn India crawls (2015-17, 2019, 2020, 2021, 2023, 2024), Naukri Sept 2025 (Hugging Face copy), Stack Overflow survey 2018-2025 (Hugging Face), Felten-Raj-Seamans AIOE (GitHub AIOE-Data/AIOE). Put raw files under `data/` or the Kaggle cache paths used in `src/load_all.py` and `src/v4_newdata.py` (kuchhbhi/latest-30k-jobs-data, crawlfeeds/monster-india-jobs-dataset, riteshmn Naukri sets).

## Run (from repo root, `PYTHONPATH=src`)
1. `python src/load_all.py` builds `data/panel.pkl`; `python src/v4_newdata.py` builds `data/panel_new.pkl` (2023-24 additions).
2. `python src/v2_build.py PERIOD` for each period (naukri15_17, monster19, naukri_pre20, naukri_octdec20, indeed20, indeed21, naukri23, linkedin23, naukri25, naukri23apr, naukri24jan, naukri24jun, naukri22may, monster21).
3. `python src/v2_analysis.py` (O1-O5, `results/v2_*.csv`), then `v3_*.py` (robustness: employer-clustered intervals, balanced employers, multiple testing, dictionary expansion, tightened rules; `results/v3_*.csv`), then `v4_newdata_analysis.py` and `v4_within_it.py` (`results/v4_*.csv`).
4. `python src/v2_figures.py`; rebuild report with `src/build_report.py` (run twice with `src/make_pages.py` between) and slides with `src/build_deck.py`.

Hand validation files: `results/validation_*.csv`, `results/v3_validation_recheck.csv`, `results/v3_strict_rules_draw.csv`. Earlier pilot scripts (`naukri22k_event_study.py`, `so_india_series.py`) are kept for the Chapter 7 pilot tables.
