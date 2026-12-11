# Reproduction

## Environment
- Python 3.11. venv packages are listed in `environment_manifest.txt`.
- RL4AMOD at commit 76bea1bae350dd76eccad163051d9fed8f8817d3.
- Our patch layer lives in `simulator_patches/` (vehicle-conservation fix in pax_step; HiGHS LP in place of CPLEX).
```
git clone https://github.com/StanfordASL/RL4AMOD && cd RL4AMOD && git checkout 76bea1bae350dd76eccad163051d9fed8f8817d3
export RL4AMOD_DIR=$PWD
pip install numpy scipy pandas networkx pulp matplotlib
```

## Tests (all must PASS)
```
python tests/test_lp_v3_parity.py     # v3 LP == v2 LP when no new option is used
python tests/test_v3_stage0.py        # queue p=1 == no queue; passenger conservation; queue LP p=1 == v3 LP
```

## Each stage
Times are wall-clock with 2 cores and `--jobs 2`.

| Stage | Command | Time |
|---|---|---|
| 1 screening (dev seeds 20-24) | `python experiments/run_v3.py --policies configs/s1_chunkA.json --scenarios stationary,surge,collapse,drift,shock_drift,false_spike,wrong_forecast,correlated --seeds 20-24 --out raw_results/stage1/s1_chunkA.csv` (same for `s1_chunkB.json`) | 1.8 h + 0.5 h |
| 1 queue screening | same scenarios/seeds, `--policies configs/t_queue.json --queue-p 0.3 --out raw_results/stage1/s1_queue_p03.csv` | 1.0 h |
| 1 analysis | `python experiments/analyze_stage1.py` | 1 min |
| 2 validation (seeds 30-39) | `configs/s2_idea1.json` (two runs), `configs/s2_idea5.json`; idea 7: `configs/s2_idea7.json --seeds 30-34 --queue-p 0.3` | 1.0+0.9+1.3+1.9 h |
| 2 analysis | `python experiments/analyze_stage2.py` | 1 min |
| latency (run ALONE) | `python experiments/latency_bench.py raw_results/latency` | 0.4 h |
| 4 confirmatory | see `decisions/preregistration_stage4.md`; output files `raw_results/confirm/*` | ~9 h |
| 4 analysis | `python experiments/analyze_confirm.py` | 1 min |
| figures | `python experiments/make_figures.py` | 1 min |

## Determinism
- Demand: `numpy.random.default_rng(10000 + seed)`, identical for every policy.
- Policy randomness: `default_rng(1_000_000 + seed)`.
- HiGHS is deterministic for a fixed input. Results reproduce to the cent on the same machine; across BLAS/CPU, differences stay below solver tolerance.

## Integrity
- `decisions/*.sha256` hold the hashes of the frozen plan, thresholds, preregistration, configs and code, recorded before the corresponding results existed.
- Every result CSV has a `_manifest.json` with the code SHA-256 prefixes of that run.

## Recompute every statistic from the stored raw results (no simulation needed)
Each command reads `raw_results/` and rewrites one file in `statistics/`. Checked on 10 Dec 2026 in a fresh clone:
all 13 recomputed files match the committed ones (largest relative difference ~1e-9, float printing only).
Needs numpy, scipy and pandas only.

```bash
python experiments/analyze_confirm.py                                                  # confirm_results.json, confirm_primary.csv
python experiments/analyze_s3b.py                                                      # s3b_results.json
python experiments/analyze_auditfix.py                                                 # auditfix.json
python experiments/analyze_trigger.py                                                  # trigger.json
python experiments/analyze_octfresh.py                                                 # octfresh.json
python experiments/analyze_szpso.py                                                    # szpso.json
python experiments/analyze_shenzhen.py raw_results/shenzhen/sz statistics/shenzhen.json
python experiments/analyze_patience.py raw_results/patience statistics/patience_sweep.json
python experiments/analyze_deadline.py raw_results/deadline statistics/deadline.json
python experiments/analyze_ed.py statistics/ed.json
python experiments/analyze_gaps.py long                                                # gaps_long.json
python experiments/analyze_gaps.py m1                                                  # gaps_m1.json
python experiments/decision_times.py                                                   # decision_times.json
git diff --stat statistics/                                                            # only float-format noise expected
```
