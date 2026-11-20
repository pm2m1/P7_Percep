# Stage-2 plan (written 2026-10-19, BEFORE any validation-seed result was seen)
Validation seeds 30-39 x 8 scenarios, Brooklyn. Never used before. Equal tuning budget per family.
Idea 1 ServiceShield vs the service-weight baseline: 6 configs each.
- Baseline family: sw w in {1,2,3,5,7.5,10}.
- Candidate family: lexi eps in {0,0.01,0.02,0.05} plus hard rho in {0.8,0.9}.
- Output: profit vs service_A (and worst-zone) frontiers.
- Pick for Stage 4: the candidate config with the largest frontier gain at matched profit, and the baseline config with the closest
  mean profit at or above the candidate's (the baseline gets the profit tie-break).
Idea 2 HorizonValue vs fixed-H tuning at matched compute: 5 configs each.
- Baseline family: fixed H in {14..18}.
- Candidate family: travel rule (alpha, h_max) in 5 settings.
- Pick: the best-profit travel config, and the fixed H whose mean H_used is closest (matched compute).
  Latency is measured only in the isolated serial benchmark.
Ideas 3-7: promoted only if Stage-1 shows a signal outside dev noise. Max 3 candidates total.

## Addendum (2026-10-19, after Stage-1 dev screening, BEFORE any validation-seed result)
Stage-1 screening verdicts (dev seeds 20-24):
- Ideas 3, 4, 6: REJECTED.
  - Idea 3: every variant within ±$200 of random S5 at equal compute, while S10 random is +$189 at 2x compute.
  - Idea 4: −$2.5k to −$9.4k.
  - Idea 6: −$17k to −$27k, and a greedy misreport earns the liar +3.8% [2.7, 4.8].
- Idea 7: screened in the queue env (decided after that screening, max 3 promoted overall).
- Promoted: idea 5 (strongest dev signal: worst-zone +7.6pp, max deprivation −7.3pp at −$794, vs sw10 +5.7pp / −3.7pp at −$762) and idea 1. Idea 2 or idea 7 takes the third slot.
Idea 5 Stage 2:
- Agents = riders grouped by origin zone (zones with ≥30 requests per episode).
- Normative entitlement = each zone is entitled to the system-wide service rate.
- Debt = cumulative served shortfall vs that entitlement.
- Candidate family: fairdebt lambda in {30,60,100,150,200,300}, 6 configs.
- Baseline families: the same 6 sw configs as idea 1 (shared runs), and the static per-step fairness floor lambda in {10,20,40}.
- Pick: the fairdebt config with the best worst-zone-service gain vs the baseline frontier at matched profit. Ref = the sw config with the closest mean profit not below it.

## Addendum 2 (2026-10-19, after the queue-env dev screening, BEFORE any validation result)
Queue-env dev screening (p=0.3, seeds 20-24 x 8 scenarios), vs queue-env CUSUM-SMPC:
- queue_mpc wc2: profit +$825 [531, 1120], abandonment −11.0% [−8.2, −13.7], wait −5.3%, positive profit in 7/8 scenarios, p95 latency ~5x.
- queue_mpc wc0: +$849, abandonment −0.5% (n.s.), wait +6.6%.
- sw30: −$2,555, abandonment −21%.
- Passenger and vehicle conservation errors are 0. No solver failures.
Third Stage-2 slot -> idea 7. Idea 2 is NOT promoted: travel rule −$287 vs fixed H15 −$442 at the same compute is within noise, so its latency gain is just "H=20 was over-provisioned". It stays as a reported tuning finding.
Idea 7 Stage 2 runs in the queue env p=0.3, validation seeds 30-34 x 8 scenarios. It is reduced to 5 seeds because a queue-MPC episode costs ~70 CPU-s.
- Candidate family: queue_mpc (p_plan 0.3) with wait_cost in {0,1,2,4}.
- Baseline family: CUSUM-SMPC with service_bonus w in {0,2,5,10}.
- Pick: the candidate with the lowest abandonment among those with profit ≥ q_cusum_smpc. Ref = q_cusum_smpc, plus the frontier comparison vs the sw family.
