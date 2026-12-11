# Numbers check — P7 Finals Deck.dc.html

## Revision 6 (12 Dec) — visible text only, no numbers changed

All file names and paths are removed from the projected slide text; speaker notes keep their sources.

| Slide | Before | After |
|---|---|---|
| 9 | "Event-triggered vs central reported without a bar (trigger_plan.md)" | "Event-triggered vs central: reported without a preregistered bar" |
| B2 | "50 fresh seeds · Holm-adjusted p < 10⁻²⁴" + "statistics/confirm_results.json, S1" | "50 fresh seeds, preregistered · Holm-adjusted p < 10⁻²⁴" |
| B2 | "statistics/confirm_results.json, S2" | deleted |
| B6 | "S3b, 10 seeds (statistics/s3b_results.json)" | "Re-run with the fixed solver, 10 fresh seeds" |

A scan of every slide found no other file names, paths or repo references in visible text. No GitHub link added.

## Revision 5 (12 Dec) — no numbers changed on existing slides

Backups are renumbered: new B2 inserted, so old B2–B6 are now B3–B7.

| Number / change | Slide | Source |
|---|---|---|
| +$819 [+$781, +$857] profit per episode vs sw10 | B2 (new) | statistics/confirm_results.json · S1 (per user; file not in this project) |
| 23 [21, 25] fewer lost riders per episode vs sw10; 50 fresh seeds; Holm p < 10⁻²⁴ | B2 (new) | statistics/confirm_results.json · S1 (per user) |
| −14.3% lost riders, −0.34% profit at p = 0.6, 10 seeds | B2 (new) | statistics/confirm_results.json · S2 (per user) |
| −9.5% / +1.26% relabelled "S3b, 10 seeds" (was "abstract") | B6 (was B5) | statistics/s3b_results.json |
| Note sources: slide 2 → auditfix.json + README.md; slide 4 → README.md; slide 12 → README.md | 2, 4, 12 | README.md not in this project; its sections not checked |
| B6 note: "number on slide 7" → "slide 6" (slide reference fix) | B6 | — |

## Revision 4 (12 Dec)

| Change | Slide | Source |
|---|---|---|
| Event-triggered row check "Pass" → "—"; footnote and speaker note added: no preregistered bar for event-triggered vs central (bars were vs the timer only) | 9 | trigger_plan.md (per user; file itself not in this project) |

The numbers themselves are unchanged: 59.7% calls, 99.06% profit, +2.1% lost riders (statistics/trigger.json).

## Revision 3 (10 Dec, from uploads/p7_slide_fixes/verified_numbers.md and sources/)
The earlier pending items for slide 11, B1 and the slide 7 chart are now resolved.

| Number | Slide | Source | Value read |
|---|---|---|---|
| Surge-episode chart; 2,788 / 3,023 / 2,465 riders lost | 7 | slides/figures/surge_lost_riders_seed1400.png via make_surge_chart.py from demo/data/brooklyn.json | same |
| −20.6% lost, +0.06% profit, shock+drift vs strong, 50 seeds | 11, B1 | raw_results/confirm/c_queue_shock_drift_*; confirm_by_scenario.csv (−380.2 riders, +$82) | same |
| −9.7% lost, +16.9% profit, shock+drift vs reactive, 20 seeds | 11, B1 | raw_results/fix1r/fresh_shock_drift.csv | same |
| B1 vs strong: −19.0/+1.34, −20.6/+0.06, −21.9/+0.23, −20.8/−0.01, −17.9/+0.59, −14.6/−0.67, −14.6/−0.50, −11.3/+1.03; all −16.5/+0.30 | B1 | raw_results/confirm/c_queue_*; confirm_by_scenario.csv | same (verified_numbers §3) |
| B1 vs reactive: −11.4/+22.0, −9.7/+16.9, −51.7/+36.9, −50.7/+17.2, −25.8/+17.8, −33.9/+16.4, −44.4/+15.9, −13.2/+16.0; all −20.5/+19.0 | B1 | raw_results/fix1r/fresh_*.csv; fix1r_fresh.json | same (verified_numbers §3) |
| Reactive rows "Pass" → "—" (no preregistered bar) | 5 | fix1r_results.md | no bar listed |
| +$19,999 [+$18,821, +$21,177] profit vs reactive | 5 | statistics/fix1r_fresh.json · reactive_vs_central | same |
| Equal-distribution "Pass" kept | 5 | ed.json ED-1..3 | all true |
| +2.3% [+1.8, +2.8] price-guided lost riders (unchanged, re-checked) | 9 | octrec_recovery.md | same |
| Q&A: 74% / 21–23% calls; stationary +14.4%, false spike +23.2%, collapse +11.5% | qa_prep | trigger_results.md | same |
| Talk time now 540 s (slide 11 note 45 s) | notes | sum of per-slide timings | — |


Repo files (`statistics/*.json`, `raw_results/`) were NOT available here; every number below is traced to the
materials that cite those files. Re-check each row against the named file before the finals.

## Revision 2 (slide numbers below refer to the NEW order: old 2+5 merged → 2; new 7 = surge episode; new 14 = summary)

- Pending (repo files not available, NOT done): slide 11 shock+drift result of our system vs reactive and vs strong (statistics/*.json); B1 full 8-regime table (statistics/*.json); slide 7 lost-riders-over-time line chart (demo/data/brooklyn.json). Slide 7 currently shows the end-of-episode totals quoted in 07_demo_README.md.
- B6 episode profit % are approximate: the README gives $145k / $144k / $121k rounded to $1k.
- B6 averages come from two seed blocks: ours vs reactive 1400–1419 (includes demo seed 1400); strong vs reactive 2100–2119.

| Number | Slide | Source | Value read |
|---|---|---|---|
| 2,788 / 3,023 / 2,465 riders lost (surge episode) | 7 | 07_demo_README.md (demo/data, seed 1400) | same |
| −11.6% ours vs reactive (episode) | B6 | 07_demo_README.md | same |
| +8.4% strong vs reactive (episode) | B6 | 07_demo_README.md | same |
| ≈ +20% ($145k vs $121k); ≈ +19% ($144k vs $121k) | B6 | 07_demo_README.md, computed | 19.8%, 19.0% |
| −11.4% / +22.0% surge avg, ours vs reactive | B6 | fix1r_results.md (claim 21) | same |
| +10.1% / +19.7% surge avg, strong vs reactive | B6 | statistics/auditfix.json A1 | same |
| −19.0% / +1.34% surge subset of 50-seed run | 6 | raw_results/confirm/c_queue_* | −18.95%, +1.34% |
| Talk time 535 s (8 min 55 s) | notes | sum of per-slide timings | — |

## Disagreements in the materials (resolved as noted)
- Shenzhen full system: abstract −9.5% / +1.26% (s3b_results.json) vs fresh seeds 1700–1719 −8.6% / +1.32% (shenzhen.json). Slide 7 uses −8.6%; −9.5% appears only on B5 as history.
- Price-guided Brooklyn: rebuilt 98.72% (fix1r) vs recovered 99.10% (octfresh). Claim 30 supersedes; slide uses 99.10%.
- Price-guided Shenzhen: 97.75% (rebuilt, claim 25) vs 98.18% (recovered, claim 31). Slide uses 98.2%.
- Event-triggered: abstract 99.2% / +1.2% / 60% vs fresh 99.06% / +2.1% / 59.7% (trigger.json). Slide uses fresh.
- MVP vs reactive: abstract +18% / −19% vs fresh +19% / −20.5%. Slide uses fresh.
- Demo README says event-triggered "99.1% over 20 seeds"; trigger.json gives 99.06%. Slide B6 uses 99.06%.
- Sudden surge vs strong baseline (−18.95%, +1.34%) has no seed count/CI in the materials.

| Number | Slide | Source file · field | Value read |
|---|---|---|---|
| 14 zones / 1,498 vehicles; 17 / 1,819 | 5 | final_report.md | same |
| 10–30 min repositioning | 2 | abstract §2 | same |
| +19.7% [+19.1, +20.3] profit, +10.1% [+8.9, +11.3] lost riders | 3, B1 | statistics/auditfix.json · A1 surge | same |
| +14.1% lost, +16.4% profit (shock+drift) | 3, 11, B1 | statistics/auditfix.json · A2 | same |
| +19% profit, −20.5% lost; $125,029 vs $105,031 | 6 | fix1r_results.md (claim 21) | same |
| +22.0% / −11.4% surge vs reactive | 6, B1 | fix1r_results.md (claim 21) | same |
| +22.3% / −43.4% vs equal-distribution | 6 | statistics/ed.json (claim 26) | same |
| −16.5% [−16.8, −16.1]; +0.30%, +$372 [+$311, +$433] | 7 | statistics/confirm_results.json | same |
| −16.9% [−17.8, −15.9], +0.45% | 7 | statistics/patience_sweep.json (claim 22) | same |
| −18.95%, +1.34% surge | 7, B1 | raw_results/confirm/c_queue_* | same |
| −8.6% [−9.3, −7.8], +1.32% Shenzhen | 7, B5 | statistics/shenzhen.json (claim 25) | same |
| 98% [98, 98] profit share; 17% [12, 21] lost share; ≈83% | 8 | statistics/auditfix.json | same |
| 34% calls, 99.10% [99.05, 99.15], +2.3% | 9, B6 | statistics/octfresh.json (claim 30) | same |
| 98.2%, −7.7% Shenzhen price-guided | 9 | statistics/szpso.json (claim 31) | 98.18%, −7.7% |
| 59.7% calls, 99.06%, +2.1% | 9, B6 | statistics/trigger.json (claim 27) | same |
| 0%, 97.75%, +23.4% decentralised | 9 | gaps_results.md / statistics/gaps_m1.json | same |
| −4.8% alarm vs timer | 9 | statistics/trigger.json | −4.8% [−5.7, −4.0] |
| −7.5% / +0.69% shift; +19.8% / −1.62% quiet | B1 | statistics/trigger.json | same |
| 328 ms vs 550 ms | 9 | raw_results/trigger/* | same |
| 80% / 22% / 0%; +3.6 / +13.7 / +17.7% | 10 | statistics/auditfix.json · B | same |
| −15.7%, +0.33%, −$824 | 11 | statistics/gaps_long.json | same |
| 13.8–21.1%; +1.26% to −0.47%; 13.0%, −0.70% | 11, B2 | statistics/patience_sweep.json | same |
| −18.7% to −22.5%; +0.59% to +1.52% | B2 | statistics/deadline.json | same |
| ≈3 s p95 vs 180 s; ~1e−12 conservation | B4 | raw_results/latency; auditfix_run.log (4.5e-12) | same |
| −9.5%, +1.26% | B5 | statistics/s3b_results.json | same |
| 100.4%, 76%, 98.8% (single episode) | B6 | 07_demo_README.md (demo/precompute.py output) | same |
