# Figures A–J: October development stage

These figures come from the October seven-idea tournament (`final_report.md`, 20 Oct 2026). Most use development or
validation seeds and earlier policy versions. They are kept as the record of that stage. They are **not** the final
results: for those, see the table in the top-level `README.md` and the files in `statistics/`.

- Still current: **I** (confirmatory statistics, 50 fresh seeds: the headline P1/P2 tests pass; FairDebt S4 fails) and
  **A** (which of the seven ideas passed each stage).
- Superseded: **H**. Its Shenzhen rows are the frozen S3 run that failed on LP time-outs; the re-preregistered S3b run and
  the full-system Shenzhen run (`statistics/s3b_results.json`, `statistics/shenzhen.json`) replace them.
- Development only: **B, C, D, E, F, G, J**.

Regenerate: `python experiments/make_figures.py`. The finals chart is `slides/figures/surge_lost_riders_seed1400.png`
(`slides/make_surge_chart.py`).
