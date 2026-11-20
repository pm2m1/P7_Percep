# Round 1 abstract draft (Problem 7). Use only if the team chooses P7; see final_decision.md

**Title:** What makes look-ahead fleet rebalancing robust to demand shifts? Change-aware stochastic MPC on a real-city AMoD benchmark

**Problem & theme chosen.** Theme 4, Problem 7: splitting a shared resource when demand keeps changing. We study autonomous mobility-on-demand: a fleet of vehicle-agents must be repositioned across city zones before passengers request rides. Repositioning a car takes 10–30 minutes and costs money, so the system must commit to moves under uncertain, shifting demand. The problem interests us because look-ahead is both the cure for slow moves and the cause of failure when its forecast goes stale.

**Understanding of the challenge.** Two facts define the crux, and we have verified both by simulation.
- **Look-ahead only pays when reallocation is slow.** With instant, free moves a reactive rule is near-optimal. That is why we use a simulator with travel times and rebalancing costs.
- **The danger is not only stale forecasts but the planning horizon.**
  - After a sudden surge, a forecast-based model-predictive controller (MPC) still out-earns a reactive rule, but it serves far fewer of the surged passengers (48% vs 81%).
  - When demand rises in several zones at once, even an MPC given *perfect* forecasts loses money with a 30-minute horizon. It refuses current requests while idle cars sit in the same zone. With a 60-minute horizon the problem disappears.
- Robustness therefore needs adaptive forecasts, calibrated uncertainty, a long enough horizon, and an objective that does not trade away passengers for profit.

**Proposed approach.**
- **Environment.** RL4AMOD (Stanford ASL, MIT licence), macroscopic Brooklyn scenario: 14 zones, 1,498 vehicles, 3-minute decisions, real trip data. We found and fixed a vehicle-accounting defect that silently deleted up to 6% of the fleet, and replaced its commercial-solver MPC with an open HiGHS linear program. The LP is verified exactly against the original model.
- **Shift injection.** We impose eight controlled, reproducible synthetic shifts on the real demand profile: stationary, local surge, zone collapse, gradual drift, shock followed by drift, false spike, wrong forecast, and correlated multi-zone rise.
- **Controller.** Scenario-based stochastic MPC: a time-expanded network LP with travel delays, a 60-minute horizon and a non-anticipative first-step decision, re-solved every step. Demand scenarios come from one of three interchangeable online estimators:
  - a Bayesian run-length posterior (Poisson–Gamma with seasonal exposure; no alarms);
  - a Poisson CUSUM change detector with forecast reset;
  - an exponentially weighted ratio.
- **Service weighting.** An optional per-passenger value in the planning objective lets operators trade profit for service explicitly.

**Minimum viable product.**
1. Rule-based baselines: equal distribution and a demand-proportional reactive allocator.
2. A planning agent that outperforms them when demand shifts suddenly. Already demonstrated in a 50-seed held-out test: change-aware stochastic MPC earns about $20k more per 2.5-hour episode than the tuned reactive rule. With service weighting it also serves 2.0 percentage points more passengers in the affected zones (95% CI 1.8–2.2).

**Stretch ambitions.**
- Shock and drift in one run (implemented).
- Longer horizons by tiling multi-day demand.
- A second city: Shenzhen is under test.
- A decentralised auction variant, in which vehicles bid for posterior-weighted demand, to stress-test the multi-agent requirement.

**Novelty / differentiation.** We do not claim a new algorithm. Stochastic MPC and online change detection are both published. Our differentiation is a controlled, equal-budget answer to *which* adaptation mechanism matters:
- **Tuning matters more than the estimator.** Under equal tuning budgets (8 configurations each), the Bayesian, CUSUM and EWMA estimators are within 0.2% of each other. On held-out seeds the Bayesian variant is *not* better than CUSUM (−$84 per episode, CI −142 to −26).
- **Bayesian uncertainty is better calibrated but does not decide better.** Its 80% predictive intervals cover 79% of outcomes, against 92% and 74% for fixed-spread alternatives. We will test whether horizon-aware calibration converts this into decision value.
- **Two "intuitive" adaptations are counter-productive.** Shortening the horizon after a detected change, and holding reserve vehicles, were both measured and rejected.

**Evaluation plan.**
- **Design:** paired-seed experiments with identical demand traces for every policy, eight shift scenarios, separate tuning, validation and untouched test seeds, and a preregistered primary contrast with success criteria.
- **Comparators:** rule-based baselines, point-forecast MPC, tuned stochastic MPC, tuned CUSUM- and EWMA-adaptive stochastic MPC, and a perfect-foresight reference (reported as a reference, not an upper bound).
- **Metrics:**
  - episode profit in US$;
  - overall service and service in the affected zones;
  - rejected requests and empty-vehicle time;
  - recovery steps after a shock;
  - planner latency (p95 under 0.4 s against a 180-second control interval);
  - detection delay and false alarms.
- **Statistics:** 95% paired confidence intervals with Holm correction, and worst-case regressions reported.

**Feasibility and risks.**
- **Feasibility.** The full pipeline already runs on CPUs with free solvers: more than 12,000 simulated episodes, no solver failures, and vehicle conservation exact to 1e-12. Split of work:
  - Member A: optimisation, Bayesian modelling, tuning.
  - Member B: simulation, experiments, statistics, demo.
- **Risks:**
  - Small effect sizes among the adaptive methods.
  - Synthetic shocks on real data rather than observed events.
  - Only 3 hours of demand data per city.
  - Waiting time is not modelled.
  - Organisers have not yet confirmed that a centralised planner over vehicle-agents meets the multi-agent requirement, or that an MIT-licensed simulator may be used. We have asked both questions.
