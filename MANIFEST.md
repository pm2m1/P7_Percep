# Claims manifest: every claim in final_report.md mapped to code, inputs and outputs

| # | Claim | Code | Config / seeds | Raw results | Statistics / figure |
|---|---|---|---|---|---|
| 1 | All 7 ideas implemented, run, conserve vehicles | `policies/policies_v3.py`, `policies/mpc_lp_v3.py`, `policies/mpc_lp_queue.py`, `experiments/run_v3.py` | `configs/t_innovations.json`, `t_queue.json`; surge seed 20 | `raw_results/stage0/*` | `decisions/feasibility_matrix.csv`, Fig A |
| 2 | v3 LP == frozen v2 LP; queue env p=1 == stock env; passenger conservation | `tests/test_lp_v3_parity.py`, `tests/test_v3_stage0.py` | n/a | `logs/test_*.log` | |
| 3 | Stage-1 screening numbers (section 5) | `experiments/analyze_stage1.py` | `configs/s1_chunkA.json`, `s1_chunkB.json`, `t_queue.json`; dev seeds 20-24 | `raw_results/stage1/*` | `statistics/stage1_main_*.csv`, `stage1_queue_*.csv`, `stage1_idea6_misreport.csv`; Figs B, F, G, J |
| 4 | Idea 1/5 frontier results; idea 7 selection | `experiments/analyze_stage2.py` | `configs/s2_idea1.json`, `s2_idea5.json`, `s2_idea7.json`; validation seeds 30-39 / 30-34 | `raw_results/stage2/*` | `statistics/stage2_*`; Figs C, E |
| 5 | Plan and thresholds frozen before results | n/a | `decisions/stage2_plan.md`, `thresholds_frozen.md` | n/a | `decisions/stage2_and_thresholds.sha256` |
| 6 | Primary PASS: −16.5% abandonment, +$372 profit | `experiments/analyze_confirm.py` (hash 6853145…) | `configs/confirm_queue.json`; fresh seeds 600-649 | `raw_results/confirm/c_queue_*` | `statistics/confirm_results.json`, `confirm_primary.csv`; Fig I |
| 7 | Dominates the service-weighted baseline (S1) | same | same | same | `confirm_results.json` → `secondary.S1_vs_sw10` |
| 8 | Robust at p=0.6 (S2) | same | `configs/confirm_queue_robust.json`; seeds 650-659 | `raw_results/confirm/r_queue_p06_*` | `S2_robust_p06`; Fig H |
| 9 | Shenzhen FAIL under frozen settings (S3); LP time-outs | same | `configs/confirm_queue_shenzhen.json`; seeds 700-709 | `raw_results/confirm/sz_queue_*` | `S3_shenzhen`; Fig H |
| 10 | FairDebt fresh-seed FAIL (S4) | same | `configs/confirm_fairdebt.json`; seeds 600-649 | `raw_results/confirm/c_fair_*` | `S4_fairdebt`; Fig I |
| 11 | Preregistration hashed before fresh runs; fresh seeds unused | n/a | `decisions/preregistration_stage4.md` | n/a | `decisions/preregistration_stage4.sha256`, `fresh_seed_check.txt` |
| 12 | Latency and LP scaling | `experiments/latency_bench.py` | recorded states, seed 900 | `raw_results/latency/*` | Fig D |
| 13 | EXPLORATORY: backlog heuristic captures little of the gain | `experiments/exploratory_backlog_heuristic.py` | validation seeds 30-34 | `raw_results/exploratory/backlog_carry_q03_val*` | `statistics/exploratory_backlog_heuristic.csv` |
| 14 | EXPLORATORY: Shenzhen failure is solver time, fixed by IPM | `experiments/diag_shenzhen_queue_lp*.py`, `experiments/exploratory_shenzhen_ipm.py` | seeds 700-701 | `raw_results/exploratory/diag_*.json`, `sz_qmpc_ipm_*` | `statistics/exploratory_shenzhen_ipm.csv` |
| 15 | Novelty audit | n/a | n/a | n/a | `literature/novelty_audit.md` |
| 16 | Rubric arithmetic, decision | n/a | n/a | n/a | `final_report.md` §13-14, `final_decision.md`, `final_rankings.md` |
| 17 | Add-ons A-D screening and validation; A passes (+0.12% fresh seeds), B/C/D fail | `policies/policies_v4.py`, `policies/mpc_lp_queue_v2.py`, `experiments/run_v4.py`, `experiments/run_addons_resumable.py`, `experiments/analyze_addons.py` | `configs/addons_v4.json`; dev 20-24, fresh 920-939 | `raw_results/addons/*` | `statistics/addons_screen*.{json,csv}`, `statistics/addons_validate*.{json,csv}`, `addons_deep_dive.md`, `decisions/addons_screening_plan.*` |
| 18 | Gap tests: 12-h long horizon (L1, L2 pass; L3 fail) and decentralized zone agents (M1a/c/d pass; M1b fail) | `experiments/run_v5.py`, `policies/policies_v5.py`, `experiments/train_zone_agents.py`, `experiments/dev_eval_zone_agents.py`, `experiments/analyze_gaps.py` | `configs/gaps_v5.json`, `configs/m1_*.json`; long 940-949, train 1000-1064, dev 20-24, test 950-969 | `raw_results/gaps/*` | `statistics/gaps_long.json`, `statistics/gaps_m1.json`, `gaps_results.md`, `decisions/gaps_plan.*` |

## Rebuilt 20 Nov 2026 (after the 23-27 Oct workspace loss)
- Claim 19, price-guided zone agents (Fix 1 rebuilt):
  - 34% coordinator calls, 98.72% of central profit, +2.2% lost riders;
  - fresh seeds 1400–1419; F1-2 FAILS (bar was ≥ 99%).
  - Files: fix1r_results.md, statistics/fix1r_fresh.json, raw_results/fix1r/fresh_*, decisions/fix1r_plan.md (+sha256).
- Claim 20, stale-service diagnostic: same budget, stale greedy service gives +14.7% lost riders vs +2.2% price-guided. Same files.
- Claim 21, Minimum Viable on fresh seeds, central vs reactive:
  - surge: +22.0% profit, −11.4% lost riders;
  - all 8 regimes: $125,029 vs $105,031, −20.5% lost riders.
  - Same files.
- Claim 22, full-system replication (p = 0.3):
  - lost riders −16.9% [−17.8, −15.9], profit +0.45%;
  - fresh seeds 1500–1509.
  - Files: patience_results.md, statistics/patience_sweep.json, raw_results/patience/p0.3_*, decisions/patience_plan.md (+sha256).
- Claim 23, patience sweep:
  - lost-rider cut 13.8–21.1% (13.0% if riders never wait);
  - profit +1.26% to −0.47%; −0.70% if riders never wait.
  - Same files.
- Claim 24, deadline-style patience (max wait 3–12 min; planner assumes geometric 10-min mean):
  - lost riders −18.7% to −22.5%, profit +0.59% to +1.52%; DL-1 and DL-2 PASS;
  - fresh seeds 1600–1609, 640 episodes.
  - Files: deadline_results.md, statistics/deadline.json, raw_results/deadline/d*_*, experiments/run_v9.py,
    experiments/deadline_driver.sh, experiments/analyze_deadline.py, decisions/deadline_plan.md (+sha256).
- All results quoted in the submitted abstract are now backed by files.
- Claim 25, Shenzhen (17 zones), fresh seeds 1700–1719, 640 episodes, 0 solver failures:
  - full system vs strong baseline: lost riders −8.6% [−9.3, −7.8], profit +1.32% [+1.26, +1.38]; SZ-5 PASS;
  - price-guided vs central: profit −2.25% [−2.30, −2.19] (SZ-2 FAIL), lost riders −8.2%; calls 34%; SZ-1/3/4 PASS.
  - Files: shenzhen_results.md, statistics/shenzhen.json, raw_results/shenzhen/sz_*, configs/shenzhen/sz.json,
    experiments/shenzhen_driver.sh, experiments/analyze_shenzhen.py, decisions/shenzhen_plan.md (+sha256).
- Claim 26, equal-distribution baseline on the MVP seeds (1400–1419, paired with stored central episodes):
  - central vs fair ED: profit +22.3% [+21.9, +22.7], lost riders −43.4% [−44.0, −42.8]; surge +23.7%; ED-1..3 PASS;
  - verbatim ED fails its rebalancing LP on 21% of steps (reported: +25.6%, −47.4%); reactive re-run identical to stored.
  - Files: ed_results.md, statistics/ed.json, raw_results/ed/ed_*, configs/ed/ed.json, experiments/run_ed.py,
    experiments/ed_driver.sh, experiments/analyze_ed.py, decisions/ed_plan.md (+sha256, v1 superseded hash kept).
- Claim 27, trigger test (Brooklyn, fresh seeds 1800–1819, 480 episodes, run on Parth's Apple Silicon Mac):
  - event-triggered vs timer at the same call budget (0.597 vs 0.580 calls/step): lost riders −4.8% [−5.7, −4.0],
    profit +0.13% [−0.01, +0.28]; shift regimes −7.5% / +0.69%; quiet regimes +19.8% / −1.62%. Verdict: TRIGGER EARNS ITS PLACE.
  - vs central: event 99.06% profit, +2.1% lost riders; timer 98.93%, +7.3%.
  - Files: trigger_results.md, statistics/trigger.json, raw_results/trigger/*, configs/trigger/*, policies/policies_trigger.py,
    experiments/run_trigger.py, experiments/trigger_driver.sh, experiments/trigger_make_timer.py, experiments/analyze_trigger.py,
    tests/test_timer_equivalence.py, decisions/trigger_plan.md (+sha256).
- Every claim in the submitted abstract (submission/submitted_abstract.pdf) is now backed: see submission/abstract_vs_archive.md.
- Claim 28 (diagnostic), October-replication check (seeds 1300–1319, the original October seeds, Parth's Mac, 480 episodes):
  central $124,306 vs October $124,296; reactive $105,291 vs $105,288 (abstract MVP numbers reproduced); rebuilt price-guided
  98.78% [98.71, 98.85] vs October 99.13% -> the 99.1/98.7 gap is the lost October code, not the seeds. Files: octrep_results.md,
  statistics/octrep.json, raw_results/octrep/*, experiments/octrep_driver.sh, experiments/analyze_octrep.py, decisions/octrep_plan.md (+sha256).
- Claim 29, October price-guided agents RECOVERED (octrec_recovery.md): serving rule verbatim from the 26 Oct chat; price
  mapping identified on dev seeds against all 4 October dev numbers (within ~0.1 pt). On October's seeds 1300–1319 (Mac):
  99.12% [99.04, 99.19] of central, +2.0% lost riders, 34% calls, +$17,919 vs reactive; all 4 Fix 1 bars PASS
  (October: 99.13%, +2.0%, +$17,925). Reproduction on used seeds. Files: policies/policies_oct.py, experiments/run_oct.py,
  configs/octrec/*, raw_results/octrec/* (dev), raw_results/octrec_test/* + statistics/octrec_test.json (Mac), decisions/octrec_plan.md (+sha256).
- Claim 30, recovered October price-guided agents CONFIRMED on fresh seeds 1900–1919 (Mac, preregistered decisions/octfresh_plan.md):
  99.10% [99.05, 99.15] of central profit, +2.3% [+1.8, +2.8] lost riders, 34% calls, +$17,798 vs reactive; all 4 Fix 1 bars PASS.
  Supersedes the rebuilt agents (claims 19–20, 98.7%) as the price-guided result. Files: raw_results/octfresh/*,
  statistics/octfresh.json, experiments/octfresh_driver.sh, experiments/analyze_octfresh.py, decisions/octfresh_plan.md (+sha256).
- Claim 31, recovered October price-guided agents on SHENZHEN (fresh seeds 2000–2019, Mac, preregistered decisions/szpso_plan.md,
  plan pushed before running): 98.18% [98.13, 98.23] of central profit (profit bar FAIL), −7.7% [−8.9, −6.5] lost riders vs central,
  34% calls, +$18,684 vs reactive. Files: raw_results/szpso/*, statistics/szpso.json, configs/shenzhen/sz_pso.json.
- Claim 32, audit fixes (auditfix_results.md; fresh seeds 2100–2119, Mac, preregistered decisions/auditfix_plan.md, plan pushed
  before running). A: plain look-ahead loses MORE riders than reactive (surge +10.1% [+8.9, +11.3]; shock_drift +14.1%
  [+12.6, +15.6]); it gives 98% of our profit gain but only 17% [12, 21] of our lost-rider gain. B: stale-service diagnostic
  CONFIRMED: fresh service 99.48% / +3.6% (closes 80% of lost-rider gap), fresh repositioning 98.78% / +13.7% (22%), stale
  98.29% / +17.7%. Files: raw_results/auditfix/*, statistics/auditfix.json, policies/policies_diag.py, experiments/analyze_auditfix.py.
