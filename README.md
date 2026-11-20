# perceptron_p7_innovation_tournament

> **Run it on your laptop:** `bash setup.sh`, see [SETUP.md](SETUP.md). **What the abstract claims and where each number is backed:** [submission/abstract_vs_archive.md](submission/abstract_vs_archive.md).
Seven candidate innovations for IIT Bombay Techfest 2026 Perceptron, Problem 7 (fleet rebalancing under demand shifts), each implemented and run through a staged, preregistered tournament against tuned baselines in RL4AMOD.

**Result:** only **QueueAware-MPC** (idea 7) survived.
- **Brooklyn, preregistered, 50 fresh seeds:** −16.5% abandoned riders and +0.3% profit vs tuned CUSUM-SMPC.
- **Shenzhen, preregistered S3b after a disclosed solver fix:** −9.5% abandoned riders and +1.3% profit.
- **The other six:** rejected.

**Read first:**
- `final_report.md`: 17 sections.
- `final_decision.md`.
- `final_rankings.md`.
- `decisions/abstract_v2.md`: draft Round-1 abstract.
- `literature/novelty_audit.md`.

| Folder | Contents |
|---|---|
| `policies/` | controllers. `mpc_lp_v3.py` (LP with floors, terminal, duals), `mpc_lp_queue.py` (queue LP), `policies_v3.py` (all 7 ideas) |
| `experiments/` | runners and analysis. `run_v3.py`, `analyze_stage1/2.py`, `analyze_confirm.py`, `analyze_s3b.py`, `latency_bench.py`, `make_figures.py`, exploratory scripts |
| `configs/` | every policy spec used, per stage |
| `decisions/` | frozen thresholds, Stage-2 plan, preregistrations, and SHA-256 hash files with timestamps |
| `raw_results/` | stage0, stage1, stage2, confirm, confirm_s3b, latency, exploratory. Per-step CSVs plus `_meta.csv` and `_manifest.json` |
| `statistics/` | derived tables and JSON results |
| `figures/` | A–J |
| `tests/` | correctness tests (all PASS) |
| `baseline/`, `simulator_patches/`, `detector/` | frozen previous-phase code |

Reproduce: see `reproduction.md`. Claims → evidence: see `MANIFEST.md`.
