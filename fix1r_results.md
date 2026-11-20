# Fix 1 rebuilt: price-guided zone agents on fresh seeds (20 Nov 2026)

**Setup:**
- Brooklyn, queue environment with p = 0.3.
- Fresh seeds 1400–1419, 8 regimes, 640 episodes.
- Plan: `decisions/fix1r_plan.md`, hashed before the run.
- Unit = seed (mean over the 8 regimes). Paired 95% t-intervals, n = 20.
- Max queue conservation error: 5.8e-12.

## Headline vs central planner (`final_qA`)

| Policy | Coordinator calls | Profit vs central | Lost riders vs central |
|---|---|---|---|
| **Price-guided agents (`psm_K3`)** | **34%** | **98.72%** (−1.28%, CI −1.37 to −1.19) | **+2.2%** (CI +1.7 to +2.6) |
| Stale plan, greedy service (`stale_K3`) | 34% | 98.56% (−1.44%) | +14.7% (CI +14.2 to +15.3) |
| Reactive allocator | 0% | 84.0% (−16.0%) | +25.8% |

## Preregistered bars

| Bar | Result |
|---|---|
| F1-1: calls ≤ 50% | ✅ PASS (34%) |
| F1-2: profit lower CI ≥ −1% | ❌ **FAIL** (lower CI −1.37%) |
| F1-3: lost riders upper CI ≤ +3% | ✅ PASS (upper CI +2.6%) |
| F1-4: beats reactive, profit lower CI > 0 | ✅ PASS (+$18,395, CI +17,198 to +19,591) |

**Overall: FAIL on F1-2.** The price-guided agents keep 98.7% of central profit, not ≥ 99%.
The bar is not relaxed.

## What changes in the abstract's claims

| Claim | Old (lost run) | Now |
|---|---|---|
| Price-guided agents | 34% / 99.1% / +2.0% | 34% / 98.7% / +2.2% |
| Stale-service diagnostic | Stale service, not stale repositioning, causes the lost riders | **Confirmed.** Same call budget: price-guided +2.2% vs stale greedy +14.7% lost riders. |

**Minimum Viable (central vs reactive):**

| Comparison | Old | Now |
|---|---|---|
| Surge regime | +21% profit, −11% lost riders | +22.0% profit, −11.4% lost riders |
| All 8 regimes | $124,296 vs $105,288; −19% lost riders | $125,029 vs $105,031 (+19.0%); −20.5% lost riders |

## Honest reading
- The price signal recovers almost all of the service quality lost by coordinating less often (+14.7% → +2.2% lost riders).
- About 1.3% of profit remains on the table at 34% of calls.
- The event-triggered variant (60% calls, 99.2% profit, +1.2% lost riders; stored, `statistics/gaps_m1.json`) remains the option that clears 99%.
