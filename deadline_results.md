# Deadline-style patience: rebuilt on fresh seeds (20 Nov 2026)

## Setup
- Brooklyn, queue environment. `final_qA` vs `q_cusum_smpc` (strong baseline).
- New environment option (`experiments/run_v9.py --queue-deadline D`): a rider waits at most (D−1)×3 min, then leaves for sure.
  - With the option off, it reproduces the stored results exactly (max difference 0.0).
- The planner still assumes geometric patience with a 10-min mean, so the patience SHAPE is wrong in every row.
- Fresh seeds 1600–1609, 8 regimes, 4 deadlines, 640 episodes.
- Preregistration: `decisions/deadline_plan.md`, hashed before the first episode.
- Unit = seed (mean over the 8 regimes). Paired 95% t-intervals, n = 10.
- Max queue conservation error: 4.1e-12.

## Results

| Max wait | Lost riders vs baseline | Profit vs baseline |
|---|---|---|
| 3 min | **−18.7%** (CI −20.4 to −17.0) | **+0.59%** (CI +0.34 to +0.84) |
| 6 min | **−20.4%** (CI −22.4 to −18.4) | **+1.12%** (CI +0.86 to +1.38) |
| 9 min | **−21.6%** (CI −23.5 to −19.6) | **+1.40%** (CI +1.20 to +1.61) |
| 12 min | **−22.5%** (CI −24.5 to −20.5) | **+1.52%** (CI +1.33 to +1.70) |

## Preregistered checks

| Check | Result |
|---|---|
| DL-1: lost-rider upper CI < 0 at every deadline | ✅ PASS (worst upper CI −17.0%) |
| DL-2: profit lower CI ≥ −1% at every deadline | ✅ PASS (worst lower CI +0.34%) |
| Sanity: conservation < 1e-6 | ✅ PASS (4.1e-12) |

## Comparison with the submitted abstract

| Claim | Abstract | Rebuilt |
|---|---|---|
| Lost riders | −20% to −22% | −18.7% to −22.5% |
| Profit | +0.9% to +1.3% | +0.59% to +1.52% |

- At 6–12 min deadlines the rebuilt numbers match the abstract within noise.
- The 3-min deadline is weaker: −18.7% and +0.59%, below the abstract's range.
  The lost write-up does not say which deadlines it covered, so the 3-min point may not have been in it.
- Suggested wording: "Deadline-style patience (3–12 min max wait): 19–23% fewer lost riders, +0.6% to +1.5% profit."

## Reading
- Hard deadlines help our planner MORE than geometric patience with the same mean. With a deadline, nobody leaves early,
  so holding cars for waiting riders pays off.
- Shorter deadlines shrink the gain, as expected: at 3 min there is little time to reach a waiting rider.

## Weakest spots (for Q&A)
- **wrong_forecast at the 3-min deadline:** profit −0.45%. It is the only negative regime cell.
- **correlated:** the lost-rider cut is the smallest of all regimes (−9% to −12%) at every deadline.
