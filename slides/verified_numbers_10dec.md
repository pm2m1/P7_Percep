# Verified numbers for the remaining slide fixes (computed 10 Dec 2026 from stored raw results)

Every number below was recomputed from per-step episode files, not copied from summaries. The overall totals
reproduce the stored headline (−16.45% lost riders vs the strong baseline; +19.0% profit and −20.5% lost riders vs
reactive), so the per-regime splits use the same data.

## 1. New slide 7: lost riders over time (replaces the bar chart)
Image: `surge_lost_riders_seed1400.png`, made by `make_surge_chart.py` from `demo/data/brooklyn.json`.
- One recorded episode: Brooklyn, sudden surge, seed 1400. From minute 45, demand in two zones jumps to 3×.
- Riders lost by the end: reactive 2,788 · strong baseline 3,023 · ours 2,465. These match the demo README.
- Caption to use: "One recorded episode, not an average. Brooklyn, sudden surge, seed 1400."
- The current bar chart on slide 7 is mis-scaled: the strong-baseline bar (3,023) is drawn almost the same length as
  the reactive bar (2,788). Replace it with this image.

## 2. Slide 11: shock + drift, our system
| Comparison | Lost riders | Profit | Seeds | Source |
|---|---|---|---|---|
| Ours vs strong baseline | **−20.6%** | +0.06% | 50 (600–649), confirm run, before confidence weighting | raw_results/confirm/c_queue_shock_drift_*; abs diff −380.2 riders, +$82 matches statistics/confirm_by_scenario.csv |
| Ours vs reactive | **−9.7%** | **+16.9%** | 20 (1400–1419), full system | raw_results/fix1r/fresh_shock_drift.csv |
| Plain look-ahead vs reactive | +14.1% | +16.4% | 20 (2100–2119) | auditfix_results.md |

Suggested slide text: "Shock + drift: ours loses 20.6% fewer riders than the strong baseline at equal profit, and 9.7%
fewer than the reactive rule; plain look-ahead loses 14.1% more."

## 3. Backup B1: all 8 regimes
Use two separately labelled tables, because the comparisons come from different runs.

**Ours vs strong baseline.** 50 fresh seeds (600–649), the headline run, before confidence weighting. Source:
raw_results/confirm/c_queue_*, cross-checked against statistics/confirm_by_scenario.csv.

| Regime | Lost riders | Profit |
|---|---|---|
| Surge | −19.0% | +1.34% |
| Shock + drift | −20.6% | +0.06% |
| Collapse | −21.9% | +0.23% |
| Stationary | −20.8% | −0.01% |
| Drift | −17.9% | +0.59% |
| False spike | −14.6% | **−0.67%** |
| Wrong forecast | −14.6% | **−0.50%** |
| Correlated | −11.3% | +1.03% |
| **All 8** | **−16.5%** | **+0.30%** |

**Ours (full system) vs reactive.** 20 fresh seeds (1400–1419). Source: raw_results/fix1r/fresh_*.csv; the totals
reproduce statistics/fix1r_fresh.json.

| Regime | Lost riders | Profit |
|---|---|---|
| Surge | −11.4% | +22.0% |
| Shock + drift | −9.7% | +16.9% |
| Collapse | −51.7% | +36.9% |
| Stationary | −50.7% | +17.2% |
| Drift | −25.8% | +17.8% |
| False spike | −33.9% | +16.4% |
| Wrong forecast | −44.4% | +15.9% |
| Correlated | −13.2% | +16.0% |
| **All 8** | **−20.5%** | **+19.0%** |

Be ready for this: in false spike and wrong forecast we earn slightly *less* profit than the strong baseline (−0.67%,
−0.50%). The queue model holds cars back for riders who end up not needing them when a shift is fake. Say it before a
judge does.

## 4. qa_prep.md: quiet-regime trigger question (verified from trigger_results.md)
**Q: In quiet regimes, alarm-triggering loses 19.8% more riders than a timer. Why?**

The trigger works by *moving* coordinator calls, not adding them. At the same overall budget (60% vs 58% of steps), it
calls on 74% of steps during shifts but only about 21–23% when demand is calm, while the timer calls on 58% everywhere.
So in calm periods the zones are coordinated far less often, and they lose more riders: stationary +14.4%, false spike
+23.2%. Overall it still wins, −4.8% lost riders [−5.7, −4.0] at the same profit (+0.13%, not significant), because shifts
are where most riders are lost. A minimum call rate in calm periods is the obvious fix, but we have **not tested it**.
Also: in collapse (demand falls) the trigger loses 11.5% more riders than the timer, so it helps when demand rises, not
when it falls. Source: trigger_results.md, fresh seeds 1800–1819, preregistered.

## 5. Two more checks
- **Slide 9, price-guided +2.3% lost riders vs central: correct.** octrec_recovery.md, fresh seeds 1900–1919: 99.10%
  [99.05, 99.15], +2.3% [+1.8, +2.8], 34% calls, bars F1-1 to F1-4 all pass.
- **Slide 5, "Pass" on the two reactive-rule rows: NOT backed.** No preregistered check exists for central vs reactive
  (fix1r_results.md lists these numbers without a bar). "Pass" on the equal-distribution row is backed (ed.json, ED-1 to
  ED-3 all true). Replace the two reactive "Pass" cells with the 95% CI: profit +$19,999 per episode
  [+$18,821, +$21,177], 20 seeds (statistics/fix1r_fresh.json, reactive_vs_central). Or show "—".
