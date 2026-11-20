# Gap tests (2026-10-22): long horizon (L) and multi-agent (M1)
- **Plan:** pass bars, configs, code and analysis were hashed before any result (`decisions/gaps_plan.md` + `.sha256`). The frozen M1 model was hashed before the fresh test.
- **Final method:** QueueAware-MPC + A ("final_qA"), queue env p=0.3, Brooklyn.

## L. Long horizon: 12-hour day, several shifts in one run, fresh seeds 940-949 (n=10)
The day is built by tiling the real 19:00-22:00 trip pattern 4 times at 0.7/1.0/0.85/1.15 demand. It contains a surge, a collapse, a false spike and a drift.

| Bar | Result | |
|---|---|---|
| L1: abandonment vs CUSUM-SMPC < 0, profit ≥ −0.5% | **−15.7%** (−1,293/day [−1,354, −1,232]); profit **+0.33%** (+$1,858 [1,116, 2,600]) | PASS |
| L2: profit vs rule-based reactive > 0 | **+$93,032/day** [90,223, 95,840] | PASS |
| L3: profit advantage not fading (last 3 h ≥ 50% of first 3 h) | by 3-h block: +1,360 / −31 / +1,353 / **−824** | **FAIL** |

- **Overall:** FAIL as preregistered.
- **Service gain grows through the day:** the abandonment advantage by block is −280 / −110 / −123 / **−780**.
- **Profit gain turns negative under the late, heavy, drifting load.** The wait cost makes the planner chase riders at a profit cost.
- **Stability:** 0 solver failures over 12 h; p95 decision time 2.8 s.
- **A adds nothing over 12 h:** final_qA $567,281 vs QueueAware-MPC alone $567,426.

## M1. Decentralized zone agents distilled from final_qA, fresh seeds 950-969 x 8 scenarios (n=20)
- **Agents:** one graph-network agent per zone, using local observations only. They do 2 neighbour message rounds plus 3-hop gossip, and serve their own riders locally.
- **Training:** behaviour cloning on 200 teacher episodes plus 1 DAgger round. The model was chosen on dev seeds; the second DAgger round did not improve it.

| Bar | Result | |
|---|---|---|
| M1a: profit ≥ 97% of the central teacher | **97.75%** (−$2,798 [−2,949, −2,648]) | PASS |
| M1b: abandonment ≤ +10% vs the teacher | **+23.4%** (+258 [244, 272]) | **FAIL** |
| M1c: beats the rule-based reactive allocator | **+$16,161** [15,428, 16,893] | PASS |
| M1d: p95 decision time < 100 ms | **2.0 ms** (teacher ≈ 2,500 ms) | PASS |

- **Overall:** FAIL as preregistered, on M1b.
- **The agents keep most of the profit but lose the service benefit.** Their abandonment (1,362/episode) is close to the rule-based allocator's (1,378), not the teacher's (1,104).
- **They are worse than the earlier hybrid "C_ma_K5"** (central plan every 5 steps + local execution): −$1,822 [−1,985, −1,660].
- **Biggest losses:** surge (−$7,796) and correlated rise (−$4,951). These are exactly the shifts where city-wide coordination matters.
- **Communication:** 274 messages per step (5 rounds over 56 directed edges); no central optimisation at run time.

## What this means for the abstract
- **Long horizon:** claim it honestly. Over a 12-hour day with four shifts, the method keeps 16% fewer lost riders and +0.3% profit, with no solver failures. Under sustained peak load the profit edge turns slightly negative while the service edge grows. Report this as a trade-off, not a failure to hide.
- **Multi-agent:** do NOT claim a working decentralized version.
  - Claim instead: a decentralized zone-agent version learned from the central planner keeps 97.7% of its profit at a thousandth of the decision time, but loses its rider-retention benefit, most clearly in city-wide surges.
  - That is honest evidence for the architecture that P7 can accept: zone agents that detect shifts locally, plus a coordinator that plans for the whole fleet.
  - Closing the remaining gap is the midway (Dec 1) goal.
