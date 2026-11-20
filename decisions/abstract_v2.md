# Round 1 abstract v2 (Problem 7): DRAFT. Numbers are from the preregistered confirmatory test. Trim to the word limit.

**Title:** Planning for passengers who wait: queue-aware stochastic MPC for fleet rebalancing under demand shifts

**Problem & theme.** Theme 4, Problem 7. A fleet of autonomous vehicles must be repositioned across city zones before demand appears. Repositioning takes 10–30 minutes, so the operator commits under uncertain demand that can shift suddenly (surges, collapses, drifts, false spikes).

**Crux.** Standard look-ahead controllers, including the RL4AMOD benchmark's MPC, assume that a request not served at once disappears. Real riders wait a few minutes and then give up. A controller that ignores this undervalues today's unserved riders and over-trades service for profit after a shock. The crux is to plan with the *queue* of waiting riders, not only the arrivals.

**Approach.**
- **Simulator.** RL4AMOD (Stanford ASL), Brooklyn (14 zones, 1,498 vehicles) and Shenzhen (17 zones, 1,819 vehicles), 3-min control.
  - Patched for vehicle conservation; open HiGHS LP in place of CPLEX.
  - Extended with a validated passenger queue: FIFO waiting cohorts, geometric abandonment, exact passenger conservation. With no waiting it is identical to the original.
- **Controller.** CUSUM-adaptive scenario MPC whose time-expanded LP carries backlog variables q_{τ+1} = (1−p)(q_τ + D_τ − x_τ) with a waiting cost. It stays an LP, about 2.5 s per decision.
- **Shifts.** Eight reproducible shift scenarios injected into real trip data.

**Minimum viable result (done).**
- Rule-based baselines (equal distribution, reactive allocator) are beaten by about $20k per episode.
- **Preregistered test, 50 unseen seeds × 8 shifts:** queue-aware MPC vs tuned CUSUM-SMPC.
  - **16.5% fewer abandoned riders** [16.1, 16.8].
  - **+0.3% profit** [+0.25, +0.35].
  - +6.4 pp worst-zone service.
  - It beats every service-weighted tuning of the baseline on both axes.
- **Riders twice as impatient:** still 7–14% fewer lost riders.
- **Second city (Shenzhen, 17 zones), preregistered fresh seeds:** 9.5% fewer lost riders and +1.3% profit, once an interior-point solver keeps decisions under 6 s (control step: 180 s).
- **Honest limits:** it loses a little profit when forecasts are misleading (false spikes, wrong forecasts). A simple heuristic that carries the backlog forward cuts lost riders by only ~1% (vs ~17%), so the gain comes from planning the queue inside the optimisation.

**Novelty.** Waiting customers in AMoD MPC are known (Zhang, Rossi & Pavone 2016). We add abandonment inside the LP, and we show under a strict protocol that it dominates the obvious fix (rewarding service). The protocol: equal tuning budgets, hashed preregistration, fresh seeds, two cities. We also report six ideas that *failed* against tuned baselines:
- service floors;
- adaptive horizons;
- decision-critical scenarios;
- policy gating;
- debt-based fairness;
- zone auctions.

**Evaluation plan.** Paired seeds with identical demand. Tuned strong baselines. Frontier comparisons for any service or fairness claim. Isolated latency benchmarks. All code, hashes and raw results are public.

**Team.** Two final-year ECE students (NIT Warangal). The system and results already exist. The work up to the Dec 1 midway is to estimate abandonment from data and to scale to 23+ zones.
