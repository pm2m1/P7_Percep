# Shenzhen: price-guided agents + full-system re-run (20 Nov 2026)

## Setup
- City `shenzhen_downtown_west` (17 zones, 1,819 vehicles), queue environment p = 0.3, 50 steps of 3 min, all 8 regimes.
- Four policies on the same episodes (paired): `final_qA` (central planner, full system), `psm_K3` (price-guided agents),
  `reactive`, `q_cusum_smpc` (strong baseline). Configs copied verbatim from Brooklyn; nothing re-tuned for Shenzhen.
- Fresh seeds 1700–1719 (n = 20), 640 episodes.
- Preregistration: `decisions/shenzhen_plan.md`, hashed before the first episode (hashes re-verified after both restarts).
- Unit = seed (mean over the 8 regimes). Two-sided 95% paired t-intervals.
- Solver failures: **0** for every policy. Max queue conservation error: 7.9e-12.
- Deviations: two container restarts killed runs mid-regime (surge, wrong_forecast). Each partial regime was deleted
  and re-run from scratch with the same seeds and config; partial outputs were never used. Logged in `logs/CHANGELOG.txt`.

## Part A: price-guided agents vs central planner

| psm_K3 vs | Profit | Lost riders |
|---|---|---|
| Central planner | **−2.25%** (CI −2.30 to −2.19) | **−8.2%** (CI −8.8 to −7.6) |
| Reactive | +12.2% of reactive profit (CI lower bound > 0) | −46% |

- Coordinator runs on 34% of steps.
- The profit gap to central is steady across regimes (about −2.1% to −2.4% in each), so it is structural, not one bad regime.

## Part B: full system vs strong baseline

| final_qA vs q_cusum_smpc | Lost riders | Profit |
|---|---|---|
| All 8 regimes | **−8.6%** (CI −9.3 to −7.8) | **+1.32%** (CI +1.26 to +1.38) |

By regime (lost riders / profit):

| Regime | Lost riders | Profit |
|---|---|---|
| stationary | −3.2% | +1.36% |
| surge | −9.4% | +0.90% |
| collapse | +0.2% | +1.40% |
| drift | −9.2% | +1.53% |
| shock_drift | −12.6% | +1.59% |
| false_spike | −1.7% | +1.20% |
| wrong_forecast | −5.0% | +1.31% |
| correlated | −9.8% | +1.31% |

October S3b (seeds 710–719, n = 10): −9.5%, +1.3%. The rebuilt result matches within noise.

## Preregistered checks

| Check | Result |
|---|---|
| SZ-1: coordinator calls ≤ 50% of steps | ✅ PASS (34%) |
| SZ-2: psm_K3 profit vs central, lower CI ≥ −1% | ❌ **FAIL** (lower CI −2.30%) |
| SZ-3: psm_K3 lost riders vs central, upper CI ≤ +3% | ✅ PASS (−7.6%) |
| SZ-4: psm_K3 profit vs reactive, lower CI > 0 | ✅ PASS |
| SZ-5: full system, lost upper CI < 0 and profit lower CI ≥ −0.5% | ✅ PASS (−7.8%, +1.26%) |
| Sanity: conservation < 1e-6 | ✅ PASS (7.9e-12) |

SZ-2 failing was stated as a possible outcome in advance. It fails more clearly than in Brooklyn (lower CI −1.37% there).

## Reading
- **Full system generalizes to Shenzhen.** Same direction and size as Brooklyn, every regime has positive profit, zero solver failures.
- **Price-guided agents trade profit for riders.** They serve 8% more riders than the central planner but earn 2.25% less.
  The central planner pays to skip low-value trips; the agents' local prices don't capture that.
- Honest line for the finals: "On Shenzhen, price-guided agents keep about 97.8% of central profit, lose 8% fewer riders,
  and need the coordinator on a third of steps." Do not claim "≥ 99%".

## Weakest spots (for Q&A)
- **psm_K3 earns less than the strong baseline** on Shenzhen (161.6k vs 163.1k, about −1%), though with 16% fewer lost riders.
  If a judge asks "why decentralize?", the answer is rider service and less coordination, not profit.
- **collapse:** full system does not cut lost riders (+0.2%); the gain there is profit only (+1.40%).
- **false_spike:** lost-rider cut only −1.7%.
