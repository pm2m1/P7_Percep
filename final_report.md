# P7 Innovation Tournament: final report
IIT Bombay Techfest 2026 Perceptron, Problem 7. Team: Parth Mishra, Nirdesh Bhandari (NIT Warangal). Report date: 2026-10-20.

> **Status (Dec 2026):** this is the October report of the seven-idea tournament stage. Later work (zone agents,
> price-guided and event-triggered coordination, audits, Shenzhen) and the current numbers are in `README.md` and
> `MANIFEST.md` (claims 19–32). Team for the finals: Parth Mishra, Nirdesh Bhandari, Bibek Chaudhary.

## 1. Answer
**Only one of the seven ideas survived: QueueAware-MPC (idea 7).** It passed a preregistered, frozen confirmatory test on 50 fresh Brooklyn seeds × 8 demand-shift scenarios. Against a tuned CUSUM stochastic MPC in the same environment:
- **Abandoned requests:** −16.5% [97.5% CI −16.8, −16.1].
- **Profit:** +$372 per episode [311, 433], i.e. +0.30%.
- **Service:** +2.4 pp overall, +2.9 pp in shock zones, +6.4 pp in the worst zone.
- **Against the best service-weighted baseline:** better on both profit and abandonment.

**Robustness and second city:**
- **Patience halved (p=0.6):** abandonment −6.7% to −14.3%; profit between −0.34% and +0.14%.
- **Shenzhen with the frozen solver settings: FAIL.** The LP timed out at 91% of steps.
- **Shenzhen re-run (S3b), preregistered fresh seeds 710-719:** the only change was the solver method, interior point instead of simplex. Result **PASS**: abandonment −9.5% [−10.0, −8.9], profit +$2,056 (+1.3%) [1,959, 2,154], 0 solver failures.

**Three caveats decide how to pitch it:**
1. **The gain exists only when passengers wait.** We added a waiting-passenger queue to RL4AMOD; in the stock simulator passengers vanish if not served immediately. With no waiting (abandonment p=1), the method reduces exactly to the baseline.
2. **Novelty is thin.** Waiting customers inside AMoD MPC is published (Zhang, Rossi & Pavone 2016). Only geometric abandonment inside the LP, plus the rigorous comparison, are ours.
3. **It costs about 5× decision time:** 3.1 s p95 in Brooklyn and 4.7 s in Shenzhen, against a 180 s control step. Shenzhen also needs an interior-point solver: the frozen simplex setting timed out, and that secondary test FAILED.

**Recommendation:** choose P7 (decision **A**, section 14). Pitch it as "planning for passengers who wait", backed by an unusually rigorous evaluation, not as a new algorithm. The other six ideas failed or were dominated by simple tuned baselines; they are reported as negative results.

## 2. Starting point (frozen from the previous phase)
- **Simulator:** RL4AMOD at commit 76bea1b, with our vehicle-conservation patch and a HiGHS LP in place of CPLEX. Brooklyn has 14 zones and 1,498 vehicles; Shenzhen downtown-west has 17 zones and 1,819 vehicles. Control step 3 min, 50-step episodes, 8 scenarios: stationary, surge, collapse, drift, shock+drift, false spike, wrong forecast, correlated.
- **Strongest baseline:** tuned CUSUM-SMPC (H=20, S=5, σ=0.1, h=5), plus its service-weighted versions (service bonus w), the reactive k=3 rule, ED, point MPC, SMPC, and an oracle perfect-foresight MPC (privileged reference, not an upper bound).
- **Previous result:** the BOCPD idea lost to CUSUM in the preregistered test (−$84 [−142, −26] in Brooklyn; −$446 [−634, −258] in Shenzhen). The standing recommendation was to switch to P3.

## 3. Protocol and safeguards
| Safeguard | How it was enforced |
|---|---|
| Separate data | Dev seeds 20-24, validation seeds 30-39, fresh confirm seeds 600-659 and 700-709. A check confirmed these never appeared in any earlier CSV (`decisions/fresh_seed_check.txt`). Seeds 300-349 are treated as history. |
| Equal tuning | Stage 2: 6 configs for the candidate family and 6 for the baseline family (idea 1); 6 vs 6+3 (idea 5); 4 vs 4 (idea 7). |
| Frozen rules | Thresholds, Stage-2 plan, preregistration, confirm configs, code and analysis script are SHA-256 hashed with timestamps *before* the results they govern (`decisions/*.sha256`). |
| No future information | Every policy sees only past and current demand. The oracle is labelled privileged. |
| Identical demand | Demand RNG `default_rng(10000+seed)` is shared by all policies; paired comparisons. |
| Runtime | Latency was measured in an isolated serial benchmark with nothing else running. In-run latencies, measured with 2 parallel jobs, are not used for claims. |
| Integrity | Every episode logs solver failures, vehicle conservation and (in the queue env) passenger conservation. |
| Deviations | Logged in `logs/CHANGELOG.txt`, the deviation note in `experiments/analyze_stage2.py`, and section 12. |

## 4. Stage 0: feasibility (Figure A)
All seven ideas were implemented and ran on one episode (surge, seed 20) with 0 solver failures and conservation error ≤ 5e-13. New code:
- `policies/mpc_lp_v3.py`: floors, terminal value, zone bonuses, duals. Parity with the frozen LP is exact (test PASS).
- `policies/mpc_lp_queue.py`: backlog and abandonment. With p=1 it equals the v3 LP (test PASS).
- `policies/policies_v3.py`: all seven policies.
- `experiments/run_v3.py`: per-zone metrics, the queue environment, diagnostics.

Queue-environment validity: with p=1 it is identical to the stock environment; passenger conservation holds to 1e-12; FIFO cohort ageing was tested.

## 5. Stage 1: screening (Figure B)
Dev seeds 20-24 × 8 scenarios, 1,800 episodes. Profit Δ is per episode vs CUSUM-SMPC (122,959 $/ep).

| Idea | Best variant | Δ profit | Other effect | Verdict |
|---|---|---|---|---|
| 1 ServiceShield | lexi ε=0.02 | −$56 | service_A +0.9 pp, worst-zone +3.1 pp | promote (needs frontier test) |
| 2 HorizonValue | travel-time horizon | −$287 | p95 −36% isolated; fixed H15 −$442 at the same latency | not promoted: just retuning |
| 3 DecisionCritical | critical S5 | −$37 | lhs +64, kmeans −10: all noise; critical costs +2.2 s/ep | **rejected** |
| 4 RiskGate | lcb | −$2,546 | switching to reactive always costs more | **rejected** |
| 5 FairDebt | λ=100 | −$794 | worst-zone +7.6 pp, max deprivation −7.3 pp (sw10: +5.7/−3.7 at −$762) | promote |
| 6 AuctionMPC | greedy | −$17,472 | clock auctions −$27k with 40k–98k msgs/ep; greedy liar gains +3.8% [2.7, 4.8] | **rejected** |
| 7 QueueAware (queue env p=0.3) | wait cost 2 | **+$825** [531, 1120] | abandonment −11%, 7/8 scenarios positive | promote |

## 6. Idea-by-idea verdicts
1. **ServiceShield-MPC: FAIL (validation).** On the Pareto frontier vs a fine service-weight sweep (w ∈ {1,2,3,5,7.5,10}), the best floor variant gained only +0.63 pp affected-zone service at matched profit. The frozen threshold was 2 pp. Plain service weighting is nearly as efficient. Floors do help worst-zone service (+2.2 pp vs the frontier), but idea 5 owns that axis.
2. **HorizonValue-MPC: FAIL as an innovation, PASS as tuning.** The travel-time horizon cuts isolated p95 latency 36% (621 → 395 ms) at 99.8% profit. A plain fixed H=15 achieves 33% at 99.6%. The difference (+$155) is inside dev noise, so the real finding is "H=20 was over-provisioned". The LP-dual terminal value recovers ~60% of the H=10 loss (−$942 vs −$2,340), but no horizon that short is needed.
3. **DecisionCritical-MPC: FAIL.** Every S=5 selection method (LHS, k-medoids, dual-weighted critical) is within ±$65 of random S=5. Doubling S=10 (+$189) beats all of them at 2× compute. With 5 scenarios and σ=0.1, the choice of scenarios does not matter in this LP.
4. **RiskGate-MPC: FAIL.** Gating to the reactive rule loses $2.5k–$9.4k per episode. MPC dominates reactive in every regime here (by about $23.6k on average), so any switch is a loss.
5. **FairDebt-MPC: FAIL by a narrow margin (validation); secondary on fresh seeds.**
   - Agents are riders grouped by origin zone. Each zone's normative entitlement is the system-wide service rate.
   - The best in-range variant (λ=60) vs sw7.5 at matched profit: worst-zone +1.66 pp [1.16, 2.16] (threshold 2 pp), max deprivation −3.1 pp, profit −$74 (n.s.), shock-zone service −2 pp.
   - It shifts the fairness frontier modestly. Fresh-seed secondary: FAIL. Fresh seeds 600-649, 800 episodes, fairdebt_l60 vs sw7.5:
- worst-zone +1.38 pp [1.08, 1.68] (threshold 2 pp);
- max deprivation −2.8 pp [−3.1, −2.5];
- profit −$97 [−144, −50];
- shock-zone service −1.9 pp.

It is a real but small fairness-frontier shift, below the bar we set..
6. **AuctionMPC: FAIL.**
   - Decentralized zone auctions lose 14–22% profit. Clock auctions are worse than the reactive rule.
   - Communication cost: 10k (greedy) to 98k (clock) messages per episode.
   - Manipulation: a zone inflating bids ×1.5 gains +3.8% served trips under greedy and +1.6% under clock_tt; it gains nothing under clock (−0.6%). No incentive-compatibility claim is made.
7. **QueueAware-MPC: PASS (primary).** See section 8. Under every evaluated configuration it dominated the service-weight frontier.

## 7. Stage 2: equal-budget tuning on validation seeds 30-39 (Figures C, E)
| Family | Configs | Selected | Validation result |
|---|---|---|---|
| service weight (baseline) | w ∈ {0,1,2,3,5,7.5,10} | n/a | frontier |
| ServiceShield | lexi ε {0,.01,.02,.05}, hard ρ {.8,.9} | lexi ε=0.02 | +0.63 pp vs frontier: FAIL |
| FairDebt | λ {30,60,100,150,200,300} (+ static floor λ {10,20,40}) | λ=60 | worst-zone +1.66 pp: FAIL (narrow) |
| QueueAware (seeds 30-34, queue env) | wait cost {0,1,2,4} vs w {0,2,5,10} | wc=4 (pre-hashed rule: lowest abandonment with profit ≥ ref) | −17.1% abandonment, +$283 [−27, 593] |

## 8. Stage 3/4: preregistered confirmatory test (Figure I)
- **Preregistration:** `decisions/preregistration_stage4.md` (SHA-256 695d2bf7…). The analysis script was hashed before any result (6853145…).
- **Primary:** q_qmpc_wc4 vs q_cusum_smpc. Queue env p=0.3, Brooklyn, fresh seeds 600-649 × 8 scenarios = 800 episodes.
- **Co-primary endpoints:** 97.5% CIs (Bonferroni), unit = seed.

| Endpoint | Estimate | 97.5% CI | Threshold | Result |
|---|---|---|---|---|
| P1 Δ abandonment | −16.5% | [−16.8%, −16.1%] | ≤ −5% and CI < 0 | **PASS** |
| P2 Δ profit | +$372 (+0.30%) | [+$311, +$433] | lower ≥ −$621 (−0.5%) | **PASS** |

- **Descriptive (95% CI):** wait −0.058 min (−10%); service +2.44 pp [2.40, 2.49]; shock-zone service +2.89 pp; worst-zone +6.44 pp [6.13, 6.76].
- **Integrity:** 0 solver failures; vehicle conservation 9e-13; passenger conservation 5e-12.
- **S1 dominance vs q_sw10:** Δ profit +$819 [781, 857] and Δ abandonment −23 [−25, −21]. **Dominates** (Holm p ≈ 1e-25).

## 9. Robustness and second city (Figure H)
**S2: patience halved (queue env p=0.6), fresh seeds 650-659 × 8 scenarios (240 episodes, 0 failures).**

| Variant vs q_cusum_smpc | Δ abandonment | Δ profit | Direction holds? |
|---|---|---|---|
| wc4, planner assumes p=0.3 (mis-specified) | −14.3% [−15.1, −13.6] | −$424 [−571, −277] (−0.34%) | yes, inside the −0.5% margin |
| wc4, planner assumes p=0.6 (matched) | −6.7% [−7.3, −6.1] | +$170 [72, 269] (+0.14%) | yes |

Reading: with impatient riders the gain shrinks. If the planner over-estimates patience, it trades about 0.3% profit for 14% fewer lost riders.

**Brooklyn primary by scenario (Fig H).** The profit gain is driven by:
- correlated rise: +$1,422;
- surge: +$1,908;
- drift: +$776.

It **loses** profit under:
- false spike: −$809;
- wrong forecast: −$591.

There, a misleading forecast makes the planner hold vehicles for riders who never come. Abandonment falls in all 8 scenarios.

**S3: Shenzhen downtown-west (17 zones), fresh seeds 700-709 × 8 scenarios: FAIL under the frozen settings.**
- Result: Δ profit −$20,791 (−12.7%); Δ abandonment +275%.
- Integrity: the candidate hit the frozen 10 s HiGHS time limit on **3,657 of ~4,000 steps** and fell back to greedy matching with no rebalancing. Vehicle and passenger conservation still held.
- Diagnosis (exploratory, `raw_results/exploratory/diag_*.json`):
  - The Shenzhen queue LP takes 10.8–17.5 s with dual simplex, against 0.7 s in Brooklyn: 83k variables against 56k, and badly degenerate.
  - HiGHS interior point solves it in 4.6 s.
- Exploratory post-hoc re-run with IPM and a 60 s limit (seeds 700-701, 16 episodes, 0 failures, p95 ≈ 4.8 s): Δ profit +1.3% (16/16 episodes better); Δ abandonment −9.1% (14/16).
- This was then **re-tested on fresh seeds under a new hashed preregistration (S3b)**:

| S3b (fresh seeds 710-719 × 8, IPM + 60 s limit) | Estimate | 95% CI | Criterion | Result |
|---|---|---|---|---|
| Δ abandonment | −83 per episode (−9.5%) | [−88, −78] | < 0 | ✔ |
| Δ profit | +$2,056 (+1.26%) | [+1,959, +2,154] | ≥ −0.5% | ✔ |
| Candidate solver failures | 0 | n/a | 0 | ✔ |
| Δ service | +0.61 pp | [0.57, 0.65] | (descriptive) | n/a |
| Δ mean wait of served riders | +0.019 min (+6%) | [0.016, 0.023] | (descriptive) | riders who would have abandoned are now served after waiting |

**S3b PASS.** Decision latency in Shenzhen: p95 4.7 s, max 5.4 s; the control step is 180 s.

## 10. Runtime and scalability (Figure D)
Isolated serial benchmark: Brooklyn, recorded states, 3 repetitions × 4 states, full decision pipeline.

| Pipeline | mean ms | p95 ms |
|---|---|---|
| CUSUM-SMPC H20 S5 (baseline) | 538 | 621 |
| fixed H15 | 366 | 419 |
| travel-time horizon | 358 | 395 |
| H15 + dual terminal (worst case: reference solve every call) | 550 | 671 |
| critical scenarios S5 | 642 | 711 |
| S10 random | 1,071 | 1,146 |
| **QueueAware H20 S5** (simplex) | **2,548** | **3,060** |
| QueueAware Shenzhen (IPM, in-run with 2 parallel jobs) | 3,804 | 4,746 |

LP scaling at H=20, S=5:
| City | Zones | Variables | Solve |
|---|---|---|---|
| San Francisco | 10 | 19k | 104 ms |
| Brooklyn | 14 | 38k | 232 ms |
| Shenzhen DW | 17 | 56k | 290 ms |
| Washington DC | 18 | 62k | 447 ms |
| Shenzhen North | 23 | 102k | 646 ms |

The queue LP adds S·(H−1)·n² backlog variables. In Brooklyn that is 1.5× the variables and 5× the time with simplex. In Shenzhen it is 1.5× the variables but 50–90× the time with simplex, because the LP is degenerate. **Interior point is required.** For 23+ zones, aggregate the OD backlog by origin. This is a midway task.

## 11. Novelty audit
Details and links are in `literature/novelty_audit.md`. None of the seven ideas is new:
- 1, 2, 5: incremental transfers.
- 3, 4, 6: published concepts.
- 7: waiting customers inside AMoD MPC is published (Zhang, Rossi & Pavone, arXiv 1509.03985; Iglesias et al., ICRA 2018). Geometric abandonment inside the time-expanded LP, with a frontier comparison against service weighting, is a small extension we did not find. **Do not claim "first" or "novel".** Claim "we show, under a preregistered test, that…".

## 12. Threats to validity and deviations
1. **Environment dependence.** The win exists only when passengers can wait. p=0.3 per 3 min (mean patience ≈ 10 min) is our choice; p=0.6 is tested in S2; no real abandonment data was used. The queue env was specified and validated in Stage 0, before any idea-7 result.
2. **Simpler-baseline threat (exploratory check, not preregistered).** "BacklogCarry" uses the frozen CUSUM-SMPC LP, with future demand augmented by what greedy matching would leave unserved, decayed by (1−p)^τ. On validation seeds 30-34 it gave +$164 [−5, 333] profit and −1.2% abandonment, against −17.1% for queue-aware MPC. Planning the queue inside the LP is what matters. This is one untuned heuristic; a tuned one could do better.
3. **Same-seed demand across environments.** The S4 FairDebt secondary reuses seeds 600-649 in the base environment. This is a different environment and a different hypothesis, and it has no bearing on the primary.
4. **Deviations:**
   - (a) Stage-2 frontier: the hashed plan said "interpolate". I switched to a Pareto envelope with a dominance rule for candidates above the baseline profit range, decided before any idea-5/7 validation result.
   - (b) Idea 7 Stage 2 used 5 validation seeds, not 10 (compute). Logged in the hashed addendum.
   - (c) Two container restarts killed runs. They were re-run with identical frozen code and seeds via a resumable per-block driver; no result was seen before re-running.
   - (d) The chunk-B RiskGate crash was fixed before any chunk-B result existed.
   - (e) **Solver change after a failed secondary.**
     - The frozen Shenzhen secondary (S3) failed because of LP time-outs. We then looked at exploratory data (2 seeds, interior point).
     - Next, we hashed a new preregistration (S3b) and ran it on new fresh seeds. S3b passed.
     - S3 is still reported as a FAIL. The Brooklyn primary used simplex, which gives the same LP optimum value, and was not re-run with IPM.
     - Read S3b as "the method transfers once the solver is fit for purpose", not as a frozen-protocol pass.
5. **Statistics.** Seed-level paired t-intervals; scenarios are averaged within seed. Scenario-level effects are descriptive.

## 13. Rubric scoring (official weights; scale 1–5)
These are our honest estimates, not judge scores. Arithmetic: Σ weight × score.

| Criterion | Weight | A: P7 + QueueAware | B: P7, evaluation only (old abstract) | D: P3 (no evidence; assumed) |
|---|---|---|---|---|
| Problem understanding & relevance | 0.20 | 4 | 4 | 3–4 |
| Technical soundness & feasibility | 0.25 | 5 | 5 | 3 |
| Innovation / novelty | 0.20 | 3 | 2 | 3–4 |
| Clarity & structure | 0.10 | 4 | 4 | 3–4 |
| Impact & rigor of evaluation | 0.15 | 5 | 5 | 3 |
| Team fit & readiness | 0.10 | 4 | 4 | 3 |
| **Weighted** | 1.00 | 0.8+1.25+0.6+0.4+0.75+0.4 = **4.20** | 0.8+1.25+0.4+0.4+0.75+0.4 = **4.00** | 0.6–0.8 + 0.75 + 0.6–0.8 + 0.3–0.4 + 0.45 + 0.3 = **3.00–3.50** |

Sensitivity: if judges mark soundness 4 for A (because it needed a solver fix to scale), A = 3.95, and A and B tie within estimation error. **The innovation alone does not clearly raise the expected Round-1 score.** What it changes is the story: from "our idea failed" to "our method passed a preregistered test in two cities against the strongest tuned baselines". That matters more for the shortlist and the finals than the rubric arithmetic shows.

The P3 column is an assumption, not evidence: we have run nothing on P3. With 11 days left, a P3 plan would be on paper only. Innovation is still P7's weakest line. A score of 3 there needs the abandonment framing and the frontier result to be stated sharply.

## 14. Decision
Labels as used here (the brief's exact wording did not survive our context reset; remap if yours differ):
- **A:** commit to P7 with the confirmed innovation as headline.
- **B:** commit to P7 as an evaluation/systems contribution; the innovation is scope-limited to one setting, or there is none.
- **C:** P7, plus a 2-day time-boxed P3 probe.
- **D:** switch to P3.
- **E:** no adequate option.

**Decision: A. Commit to P7, with QueueAware-MPC as the headline, pitched honestly.**

Why A, by the preregistered rule:
- The primary passed.
- S2 robustness held in direction.
- The second-city check passed after a disclosed solver fix (S3b on fresh seeds).
- S3 under the frozen settings failed and is reported.

Why not D (P3):
- With 11 days to the deadline we have zero P3 evidence, and P7 now has a working, confirmed result.
- The earlier memo's case for switching was "P7's planned differentiator failed". That premise no longer holds.

Conditions that would change this:
- If organisers confirm that P7 must be multi-agent, decentralised agents, our centralised controller is a weak fit. Idea 6 showed decentralisation costs 14–22% here.
- If the team cannot accept a "modest-novelty, high-rigor" pitch.

In either case, C (a 2-day P3 probe ending Oct 23) is the fallback.

## 15. Two-member work division and plan to Oct 31
| Date | Parth (systems/experiments) | Nirdesh (method/writing) |
|---|---|---|
| Oct 21–22 | Make IPM the default queue-LP solver in code (not a monkeypatch); re-run the unit tests; a Brooklyn spot-check that results match | Rewrite the abstract around "passengers who wait" (draft in `decisions/abstract_v2.md`) |
| Oct 23–24 | Produce 3 figures for the abstract (frontier, robustness, latency) | Tighten the novelty wording against Zhang 2016 / Iglesias 2018 |
| Oct 25–27 | Freeze the repo; README; one-command reproduction | Internal review against the rubric; cut to the word limit |
| Oct 28–29 | Buffer: re-run anything a reviewer questions | Buffer |
| Oct 30 | Final read-through together | Final read-through together |
| **Oct 31** | **Team leader submits on techfest.org** | |

Midway (Dec 1) stretch goals:
- abandonment estimated from data instead of assumed;
- origin-aggregated backlog for 23+ zones;
- an RL policy trained in the queue env as a comparison.

## 16. Reproducibility and claims manifest
See `reproduction.md`, `environment_manifest.txt`, `source_manifest.txt`, and `MANIFEST.md`. MANIFEST.md maps every claim above to its code, config, raw CSV and statistics file.

## 17. Final question, answered
*Which innovation provides the strongest meaningful advantage? Is it original, reproducible, and strong enough to justify P7 over P3?*

**QueueAware-MPC (idea 7) is the only one of the seven with a meaningful, confirmed advantage.**

| Question | Answer |
|---|---|
| **Advantage** | Against the strongest tuned baseline in the waiting-passenger environment: 16.5% fewer lost riders and +0.3% profit in Brooklyn (preregistered, 50 fresh seeds); 9.5% fewer and +1.3% profit in Shenzhen (preregistered S3b, after a solver fix). It beats every service-weighted tuning of the baseline on both axes. It loses profit in false-spike and wrong-forecast scenarios. |
| **Original?** | Only modestly. Waiting customers in AMoD MPC are published; abandonment inside the LP and the frontier result are our increment. Never call it "novel" or "first". |
| **Reproducible?** | Yes. Hashed plans, fresh seeds, deterministic HiGHS, 0 failures in all confirmatory runs that count, one-command reproduction, every claim mapped in MANIFEST.md. |
| **Strong enough to choose P7 over P3?** | Yes, mainly because P3 has no evidence and 11 days remain, not because the novelty is strong. Expected rubric score is ~4.0–4.2 for P7 vs an assumed 3.0–3.5 for a paper-only P3. |

**The other six ideas failed:**
- service floors (+0.6 pp vs a 2 pp bar);
- adaptive horizon (just retuning);
- decision-critical scenarios (noise);
- policy gating (−$2.5k);
- debt fairness (+1.4 pp vs a 2 pp bar);
- auctions (−14% to −22% profit, and manipulable).

These failures are themselves useful evidence for the "rigor" criterion.
