# Audit fixes: results (fresh seeds 2100–2119, Parth's Mac, 24 Nov 2026)

Preregistered: decisions/auditfix_plan.md (+ .sha256), plan pushed to GitHub (commit 9f37940) BEFORE the run; results commit 1d88768.
Machine: macOS-26.6 arm64, Python 3.11.16. Brooklyn, queue p = 0.3, 8 regimes x 20 seeds x 6 policies = 960 episodes.
Solver failures 0 for every policy; vehicle conservation error 4.5e-12.

## A. Plain look-ahead (strong baseline, no queue model) vs reactive
| Regime | Lost riders vs reactive | Profit vs reactive | Verdict |
|---|---|---|---|
| surge (A1, primary) | +10.1% [+8.9, +11.3] | +19.7% [+19.1, +20.3] | CONFIRMED: look-ahead alone loses MORE riders |
| shock_drift (A2) | +14.1% [+12.6, +15.6] | +16.4% [+15.7, +17.1] | CONFIRMED |

Share of our full planner's gain over reactive already delivered by plain look-ahead (all 8 regimes, bootstrap CI):
- profit: 98% [98, 98]  -> "most of the gain is look-ahead itself" HOLDS for profit
- lost riders: 17% [12, 21] -> does NOT hold; the queue model delivers ~83% of the lost-rider gain

## B. Stale service vs stale repositioning (coordinator every 5 steps), vs central
| Variant | Profit vs central | Lost riders vs central | Lost-rider gap closed |
|---|---|---|---|
| stale_K5 (both stale) | 98.29% | +17.7% | 0% |
| fresh service, stale repositioning | 99.48% | +3.6% | 80% |
| fresh repositioning, stale service | 98.78% | +13.7% | 22% |
VERDICT B: CONFIRMED (all three preregistered conditions met). Fresh-seed numbers match October's dev numbers
(99.4 / +3.5, 98.7 / +13.7, 98.2 / +17.6) within 0.1 pt.

## Lines to use
- "Look-ahead MPC (prior work) gives almost all of the profit gain (98%), but on its own it loses 10% MORE riders than the
  reactive rule in a surge. Our queue-aware model is what turns that into fewer lost riders: 83% of the lost-rider gain."
- "Stale service, not stale repositioning, causes most multi-agent loss: refreshing only service closes 80% of the lost-rider
  gap to central; refreshing only repositioning closes 22% (fresh seeds, preregistered)."

Files: raw_results/auditfix/*, statistics/auditfix.json, auditfix_run.log, policies/policies_diag.py, experiments/run_audit.py,
experiments/analyze_auditfix.py, configs/auditfix/auditfix.json, raw_results/auditdev/* (dev check, cloud x86).
