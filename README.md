# Cooperative Zone Agents and Queue-Aware Look-Ahead under Shifting Demand

Optiver Perceptron Hackathon, Techfest 2026, IIT Bombay: Theme 4, Problem 7 ("Splitting a shared resource when demand
keeps changing"). Team: Parth Mishra, Nirdesh Bhandari, Bibek Chaudhary (NIT Warangal).

A city's idle vehicles are split between zones while demand shifts. One agent per zone watches local demand with a
Poisson CUSUM detector. A look-ahead coordinator (stochastic MPC, a 60-minute time-expanded LP) plans repositioning
and models the riders who wait and give up as a queue: q(t+1) = (1 − p)(q(t) + arrivals − served). The zones call the
coordinator every step (central), every 3rd step with LP prices (price-guided), or on a detector alarm (event-triggered).
Simulator: RL4AMOD (Stanford ASL, MIT licence) on real trip data, Brooklyn (14 zones, 1,498 vehicles) and Shenzhen
(17 zones, 1,819 vehicles), 8 demand regimes, 3-minute steps.

**Start here:** [slides/P7_finals.pptx](slides/P7_finals.pptx) (finals deck) ·
[demo/README.md](demo/README.md) (live demo) ·
[submission/midway_report.pdf](submission/midway_report.pdf) ·
[submission/abstract_vs_archive.md](submission/abstract_vs_archive.md) (every abstract number → file) ·
[MANIFEST.md](MANIFEST.md) (claims 1–32 → code, seeds, raw files, statistics)

## Results (all preregistered, fresh seeds; unit = seed, paired)

| Result | Number | Seeds | File |
|---|---|---|---|
| Ours vs strong baseline (same detector + LP, no queue), Brooklyn | lost riders **−16.5%** [97.5% CI −16.8, −16.1], profit +0.30% (+$372 [+311, +433]) | 50 (600–649) | statistics/confirm_results.json |
| Full system replication | −16.9% [−17.8, −15.9], +0.45% | 10 (1500–1509) | statistics/patience_sweep.json |
| Shenzhen, full system | −8.6% [−9.3, −7.8], +1.32% | 20 (1700–1719) | statistics/shenzhen.json |
| Minimum Viable: vs reactive rule | profit +19.0% ($125,029 vs $105,031), lost riders −20.5% | 20 (1400–1419) | statistics/fix1r_fresh.json |
| Minimum Viable: vs equal-distribution | +22.3%, −43.4% (all bars pass) | 20 | statistics/ed.json |
| Plain look-ahead vs reactive, surge | lost riders **+10.1%** [+8.9, +11.3], profit +19.7% | 20 (2100–2119) | statistics/auditfix.json |
| Share of our gain from plain look-ahead | profit 98%, lost riders 17% [12, 21] | 20 (2100–2119) | statistics/auditfix.json |
| Price-guided agents, 34% calls, Brooklyn | 99.10% [99.05, 99.15] of central profit, +2.3% lost riders (all bars pass) | 20 (1900–1919) | statistics/octfresh.json |
| Price-guided agents, Shenzhen | 98.18% (fails the ≥ 99% bar), −7.7% lost riders | 20 (2000–2019) | statistics/szpso.json |
| Event-triggered, 60% calls | 99.06% of central profit, +2.1% lost riders; vs a timer at the same budget −4.8% [−5.7, −4.0] lost riders | 20 (1800–1819) | statistics/trigger.json |
| Stale service vs stale repositioning | refreshing service closes 80% of the lost-rider gap, repositioning 22% | 20 (2100–2119) | statistics/auditfix.json |
| Decision time (mean) | event-triggered 328 ms vs central 550 ms | 20 (1800–1819) | statistics/decision_times.json |

**Failed checks, reported as such:** fully decentralised learned agents +23.4% lost riders vs central (bar ≤ +10%,
statistics/gaps_m1.json); 12-hour day, heaviest 3-hour block −$824 (statistics/gaps_long.json); price-guided in Shenzhen
98.18% (bar ≥ 99%); FairDebt on fresh seeds (statistics/confirm_results.json, S4); the first frozen Shenzhen run failed on
LP time-outs (S3) before a disclosed solver fix (S3b).

**Limitations:** rider patience is assumed (swept in `patience_results.md` and `deadline_results.md`, simulation only);
demand shocks are synthetic, layered on real trip demand; the 12-hour day is synthetic.

## Reproduce
- Environment and simulator: `bash setup.sh` (see [SETUP.md](SETUP.md)).
- Every file in `statistics/` can be recomputed from `raw_results/` without re-simulating; see the last section of
  [reproduction.md](reproduction.md). Checked 10 Dec 2026: all 13 recomputed files match the committed ones.
- Plans, pass bars and analysis code were hashed (`decisions/*.sha256`) and, from November, pushed before each run.

## Repository map
| Folder | Contents |
|---|---|
| `policies/` | controllers: queue-aware LP (`mpc_lp_queue*.py`), zone agents and coordination modes (`policies_v4/v5/oct.py`), diagnostics |
| `detector/` | Poisson CUSUM and BOCPD detectors |
| `experiments/` | runners, drivers and `analyze_*.py` for every result |
| `configs/`, `decisions/` | policy specs; preregistrations, frozen bars, fresh-seed checks, hashes |
| `raw_results/`, `statistics/` | every stored episode (per-step CSVs, manifests); derived statistics |
| `demo/` | offline live demo: two cities, eight shifts, five controllers |
| `slides/` | finals deck and the script for its one generated chart |
| `figures/` | October development-stage figures (seven-idea tournament); see `figures/README.md` |
| `submission/` | submitted abstract, midway report, clarifications, earlier drafts |
| `final_report.md` | October tournament report (seven ideas, one promoted) |
