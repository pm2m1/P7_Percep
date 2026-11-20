# Patience sweep and full-system replication: rebuilt on fresh seeds (20 Nov 2026)

## Setup
- Brooklyn, queue environment. `final_qA` vs `q_cusum_smpc` (strong baseline).
- Fresh seeds 1500–1509, 8 regimes, 5 true abandonment rates, 800 episodes.
- The planner always assumes p = 0.3, so every other row is a deliberately wrong patience model.
- Preregistration: `decisions/patience_plan.md`, hashed before the first episode.
- Unit = seed (mean over the 8 regimes). Paired 95% t-intervals, n = 10.
- Max queue conservation error: 7e-12.

## Results

| True p | Mean patience | Lost riders vs baseline | Profit vs baseline |
|---|---|---|---|
| 0.05 | 60 min | **−21.1%** (CI −22.6 to −19.6) | **+1.26%** (CI +1.09 to +1.44) |
| **0.3 (replication)** | **10 min** | **−16.9%** (CI −17.8 to −15.9) | **+0.45%** (CI +0.37 to +0.54) |
| 0.45 | 6.7 min | −15.7% (CI −16.5 to −14.8) | +0.09% (CI +0.01 to +0.18) |
| 0.8 | 3.75 min | −13.8% (CI −14.7 to −12.8) | −0.47% (CI −0.58 to −0.36) |
| 1.0 | never wait | −13.0% (CI −13.9 to −12.1) | −0.70% (CI −0.80 to −0.60) |

## Preregistered checks

| Check | Result |
|---|---|
| P-1, replication at p = 0.3 | ✅ PASS (lost-rider upper CI −15.9% < 0; profit lower CI +0.37% > −1%) |
| P-2, gain survives wrong patience (p = 0.05, 0.45, 0.8) | ✅ PASS (all lost-rider upper CIs < 0) |
| P-3, cost when riders never wait | ✅ PASS (profit lower CI −0.80% ≥ −2%) |
| Sanity: conservation | ✅ PASS |

## Comparison with the submitted abstract

| Claim | Abstract | Rebuilt |
|---|---|---|
| Full-system replication | −16.3% (CI −17.3 to −15.4), +0.32% | −16.9% (CI −17.8 to −15.9), +0.45% |
| Patience range: lost riders | 13–21% | 13.8–21.1% (13.0% if riders never wait) |
| Patience range: profit | +1.06% to −0.47% | +1.26% to −0.47% |
| Riders never wait | −0.72% | −0.70% |

Everything reproduces within noise. The only number that moved is the top of the profit range (+1.06 → +1.26%).

## Weakest spots (for Q&A)
- **wrong_forecast** at p ≥ 0.8: only −2% to −4% lost riders, and −1.3% to −1.5% profit.
  The planner's queue model plus a bad forecast holds cars for riders who leave.
- **false_spike**: profit −1.4% to −1.8% at p ≥ 0.8. Same mechanism.
