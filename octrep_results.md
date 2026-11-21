# October-replication check: rebuilt code on the original October seeds 1300–1319 (21 Nov 2026)

Run on Parth's Apple Silicon Mac, 480 episodes, plan hashed (`decisions/octrep_plan.md`). Diagnostic only: these seeds were
already used in October, so nothing here is a new confirmatory result.

| Per episode, mean over 8 regimes × 20 seeds | Now (rebuilt code, Mac) | October (original code, x86) |
|---|---|---|
| Central planner profit | $124,306 | $124,296 |
| Reactive baseline profit | $105,291 | $105,288 |
| Price-guided agents vs central | **−$1,521 (98.78% [98.71, 98.85])** | −$1,083 (99.13%) |
| Price-guided lost riders vs central | +1.3% [+0.9, +1.8] | +2.0% |
| Price-guided vs reactive | +$17,495 | +$17,925 |
| Coordinator calls | 34% | 34% |

Fix 1 bars on these seeds: F1-1 calls PASS, F1-2 profit (lower CI ≥ −1%) **FAIL** (−1.29%), F1-3 lost riders PASS, F1-4 vs reactive PASS.

## What it shows
- **The simulator, demand, central planner and reactive baseline reproduce October to within 0.01%**, even on a different
  machine. The abstract's Minimum-Viable numbers ($124,296 vs $105,288, +18%) are reproduced on their own seeds.
- **The price-guided agents do not.** Same seeds, same environment, same central planner: the only thing that differs is the
  agents' code, rewritten on 19 Nov from the written description. October's version kept 99.13%; the rebuild keeps 98.78%
  on October's seeds and 98.72% on fresh seeds 1400–1419. So the 99.1 vs 98.7 gap is an implementation difference, not luck
  of the seeds. The rebuild trades a little profit for fewer lost riders (+1.3% vs +2.0%).
- Already known from the 19 Nov rebuild (`decisions/fix1r_plan.md`): the written description implemented literally
  ("serve only while trip value > 0") keeps only 95.85%; the lost October code had some detail the write-up does not record.

## What to say
"Price-guided agents keep about 99% of central profit with the coordinator on a third of steps: 99.1% in our original run,
98.7–98.8% in the rebuilt version on both the original and fresh seeds." Quote 98.7% as the number with files behind it.
