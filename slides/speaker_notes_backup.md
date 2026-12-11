# Speaker notes removed from the deck on 12 Dec (backup)

## 01 Title
(20 s) We are Parth, Nirdesh and Bibek, NIT Warangal. Theme 4, Problem 7: splitting a shared resource when demand keeps changing. Every number traces to a stored file, and we will show the three results that failed their preregistered checks.

## 02 Problem and set-up
(55 s) The shared resource is a city's idle vehicles. Moving an empty car takes 10–30 minutes, so every allocation bets on future demand. After a shift, riders queue where cars can't reach in time, and give up. We test on the RL4AMOD simulator with real trip data: Brooklyn, 14 zones, 1,498 vehicles; Shenzhen, 17 zones, 1,819 vehicles; eight demand regimes including shock plus drift. Baselines: reactive, equal-distribution, and a strong baseline — same detector and LP, no queue model. Unit = seed, paired, preregistered on fresh seeds. Sources: statistics/auditfix.json; README.md.

## 03 Hook
(40 s) Plain look-ahead MPC is prior work. In a sudden surge it earns +19.7% profit over the reactive rule, CI +19.1 to +20.3, but loses 10.1% MORE riders, CI +8.9 to +11.3. In shock plus drift: +14.1%. Fresh seeds 2100–2119. Source: statistics/auditfix.json (claim 32).

## 04 Architecture
(50 s) Each zone agent sees only local state, runs a two-sided Poisson CUSUM detector and, after an alarm, reports a confidence-weighted demand level. The coordinator is a stochastic MPC: a network LP over 60 minutes and 5 demand scenarios, with the rider backlog as a state that drains by abandonment. It sends back a plan — and in price-guided mode the LP prices V and W. Central plans every step; event-triggered on an alarm or every 5 steps; price-guided every 3rd step. Zones serve riders and dispatch cars every step; the simulator feeds back what happened. Between calls, event-triggered zones serve highest fare first. Source: README.md (system description); clarification #4.

## 05 Minimum Viable
(35 s) Minimum Viable is met. On 20 fresh seeds our planner beats the reactive rule by 19% profit — +$19,999 per episode, CI +$18,821 to +$21,177 — and 20.5% fewer lost riders; there was no preregistered bar for this comparison. Against equal-distribution: +22.3% profit and 43.4% fewer lost riders, all three bars pass. Most of this profit gain is look-ahead itself. Sources: statistics/fix1r_fresh.json, ed.json (claims 21, 26).

## 06 Headline
(50 s) Against the strong baseline — same detector and LP, no queue model. Brooklyn, 50 fresh seeds 600–649: lost riders −16.5% at unchanged profit, +0.30% or +$372 per episode. 97.5% Bonferroni CIs for the two co-primary tests: −16.8 to −16.1%, and +$311 to +$433. The full system with confidence weighting replicates on 10 new seeds: −16.9% [−17.8, −15.9], +0.45%. Shenzhen, 20 fresh seeds: −8.6% [−9.3, −7.8], +1.32%. In the surge subset of the 50-seed run, before confidence weighting: −19.0%, +1.34%. Sources: confirm_results.json; patience_sweep.json; shenzhen.json; raw_results/confirm/c_queue_*.

## 07 Surge episode
(30 s) One recorded surge episode, Brooklyn seed 1400 — the one in our demo. From minute 45, demand in two zones jumps to 3×. By the end the reactive rule has lost 2,788 riders, the strong baseline 3,023, our planner 2,465. One episode, not an average. Source: slides/make_surge_chart.py from demo/data/brooklyn.json; matches 07_demo_README.md.

## 08 Decomposition
(40 s) Across all 8 regimes, plain look-ahead gives 98% of our profit gain over reactive, but only 17% of our lost-rider gain, CI 12 to 21. The queue model gives about 83%. Source: statistics/auditfix.json; clarification #1.

## 09 Price of autonomy
(50 s) In Brooklyn, price-guided agents call the coordinator on 34% of steps and keep 99.10% of central profit [99.05, 99.15], +2.3% lost riders; all four bars pass. Event-triggered: 59.7% of steps, 99.06%, +2.1% — reported without a bar; the trigger plan only had bars vs the timer (trigger_plan.md). Decentralised learned agents: 97.75% and +23.4% lost riders — failed the preregistered ≤ +10% bar. In Shenzhen, price-guided keeps 98.2% — fails the 99% bar — with 7.7% fewer lost riders than central. Alarms beat a timer by 4.8% fewer lost riders at the same budget; mean decision time 328 vs 550 ms. Sources: octfresh.json, szpso.json, trigger.json, gaps_results.md.

## 10 Stale service
(40 s) Why do multi-agent modes lose riders? With the coordinator every 5 steps, refreshing only service closes 80% of the lost-rider gap to central (+3.6% vs +17.7%); refreshing only repositioning closes 22% (+13.7%). Preregistered, fresh seeds 2100–2119. Source: statistics/auditfix.json §B.

## 11 Stretch goals
(45 s) Shock plus drift: we lose 20.6% fewer riders than the strong baseline at equal profit, +0.06% (50 seeds), and 9.7% fewer than the reactive rule with +16.9% profit (20 seeds); plain look-ahead loses 14.1% more. The synthetic 12-hour day: −15.7% lost riders, +0.33% profit — but it failed its check, −$824 in the heaviest 3-hour block. Patience: with true mean patience from 60 to 3.75 minutes, lost riders still fall 13.8 to 21.1%. Sources: raw_results/confirm/c_queue_shock_drift_*; raw_results/fix1r/fresh_shock_drift.csv; gaps_long.json; patience_sweep.json.

## 12 Prior work
(35 s) Tresca et al. drop unserved requests, so there is no queue. Zhang and Tsao: waiting without abandonment or detection. Li et al.: abandonment in steady state, no online re-planning. Hayashi and Sakurama: dual prices for rebalancing; we price service. Gama et al.: learned decentralised controllers; we measure the price of autonomy down to that level. Sources: submission/prior_art_audit.pdf and our Round-1 abstract, §6 (submission/submitted_abstract.pdf)

## 13 Limitations
(25 s) Rider patience is assumed and tested only in simulation. The shocks are synthetic, layered on real demand. The 12-hour day is synthetic.

## 14 Summary
(25 s) Three things to take away. Modelling the rider queue cuts lost riders 16.5% at unchanged profit. Look-ahead gives the profit gain; the queue model gives most of the lost-rider gain. And price-guided agents keep 99.1% of central profit in Brooklyn on a third of the calls — 98.2% in Shenzhen, which misses our bar.

## 15 Demo
Hand over to Bibek for the 3-minute demo (07_demo_README.md walkthrough): 1) surge, reactive vs central; 2) strong baseline loses more riders than reactive; 3) price-guided call strip; 4) event-triggered; 5) false spike; 6) Shenzhen; 7) Run live with a judge's seed. Recorded episodes are single seeds (Brooklyn 1400, Shenzhen 1700) and can differ from the 20–50 seed averages — say so.

## B1 Regime results
Backup. Left: ours vs the strong baseline, 50 fresh seeds 600–649, the headline run before confidence weighting (raw_results/confirm/c_queue_*, cross-checked against statistics/confirm_by_scenario.csv). Right: full system vs reactive, 20 fresh seeds 1400–1419 (raw_results/fix1r/fresh_*.csv; totals reproduce statistics/fix1r_fresh.json). Say it before a judge does: in false spike and wrong forecast we earn slightly less profit than the strong baseline (−0.67%, −0.50%) — the queue model holds cars back for riders who end up not needing them when a shift is fake.

## B2 Service-weighted baseline
Backup. Answers two questions. Why not just add a service weight to the look-ahead planner? We tested that baseline (sw10): our queue model still earns +$819 per episode [+$781, +$857] and loses 23 fewer riders per episode [21, 25], 50 fresh seeds, Holm-adjusted p < 10⁻²⁴ (statistics/confirm_results.json, S1). What if riders give up faster? With abandonment p = 0.6 instead of 0.3, we still lose 14.3% fewer riders, at −0.34% profit, 10 seeds (same file, S2).

## B3 Patience
Backup. Planner assumes geometric patience with a 10-minute mean. Mean-patience sweep (patience_results.md, fresh seeds 1500–1509): lost-rider cut 13.8–21.1%; 13.0% if riders never wait; profit +1.26% at 60-min mean to −0.47% at 3.75 min; −0.70% if riders never wait. Deadline-style patience, max wait 3–12 min (deadline_results.md, fresh seeds 1600–1609, 640 episodes): lost riders −18.7% to −22.5%, profit +0.59% to +1.52%; DL-1 and DL-2 pass. Say '19–23%, +0.6 to +1.5%'.

## B4 Statistics
Backup. Unit of analysis is the seed; every comparison is paired on the same seed and regime. Headline uses two co-primary tests with Bonferroni 97.5% CIs; Holm for secondary families. Before every fresh-seed run, the plan, pass bars and analysis code are hashed (decisions/*.sha256) and, for recent runs, pushed to GitHub first (e.g. auditfix plan commit 9f37940, results 1d88768). Fresh seeds are checked unused (decisions/fresh_seed_check.txt).

## B5 Solver
Backup. The coordinator LP is solved with HiGHS. In Brooklyn the p95 solve time is about 3 s against a 180 s control step (raw_results/latency, Fig D). If the LP fails, zones fall back to greedy local service with no repositioning (policies/policies_v3.py). Vehicle conservation error ~1e-12 (4.5e-12 in the audit run); 0 solver failures in the audit and Shenzhen fresh runs.

## B6 How the Shenzhen result was obtained
Backup. The first frozen Shenzhen run (seeds 700–709) FAILED on LP time-outs (claim 9). Exploratory diagnosis showed solver time, fixed by an interior-point method (claim 14, seeds 700–701). We re-preregistered with IPM: s3b gave −9.5% / +1.26% (statistics/s3b_results.json), 10 seeds. The full system was then run on 20 fresh seeds 1700–1719: −8.6% [−9.3, −7.8], +1.32% [+1.26, +1.38], SZ-5 pass — that is the number on slide 6.

## B7 Demo vs averages
Backup. The demo replays one recorded episode per shift and controller (Brooklyn seed 1400). Surge averages over 20 fresh seeds: ours vs reactive +22.0% profit, −11.4% lost riders (seeds 1400–1419, which include the demo seed; fix1r_results.md); strong baseline vs reactive +19.7%, +10.1% lost riders (seeds 2100–2119; auditfix.json). Episode values from 07_demo_README.md; episode profits are given there only to the nearest $1k, so profit % are approximate. No 20-seed surge-only averages exist in the materials for price-guided or event-triggered.
