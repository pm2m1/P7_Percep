# Recovering the October (26 Oct) price-guided zone agents (21 Nov 2026)

## Sources
- **Recovered word for word** from the chat history (26 Oct, chat turn 199): the zone agents' serving rule `price_serve`
  and the between-call step of `PriceServeMA` -> `policies/policies_oct.py::price_serve_oct`, `PriceServeOct.plan`.
- **Not recoverable** (written outside this chat; files lost): October `SurpriseMA` (coordinator class) and the October
  LP code that produced the price tables `car_val` and `rider_val`.
- Known from the chat about them: coordinator called every K steps (trigger "refract", R = 1000); K = 1 reproduced the
  central planner exactly; `car_val` = value of an extra idle vehicle per zone and step; `rider_val` = per-zone value of not
  leaving a rider waiting.

## Method: identify the missing price mapping on DEV seeds 20–24 only, against October's dev-screen fingerprint
Coordinator and LP = the rebuilt ones. Check first: the rebuilt stale-plan variant gives 98.49% / +13.8% on dev,
October reported 98.5% / +13.8% -> the coordinator, LP and environment match October.

| Stage | Question | Result |
|---|---|---|
| 1 | Car-value timing (variant without rider value, K = 5) | shift 0 gives **94.02% / +45.1%** = October 94.0% / +45%. October car values = rebuilt car values. |
| 2–3 | How the per-OD waiting-rider duals become one value per zone | mean / sum / min / demand-routes-only: far off. **max over destinations of (−dual)**: 99.05% / +1.4% (Oct 99.07% / +2.1%) |
| 4 | Scale of that value | ×0.7 (= 1 − p_plan, the chance a rider is still waiting next step): **99.09% / +2.1%** |
| 5 | Validation on the two fingerprint points NOT used to choose it | K = 5: **98.81% / +4.1%** (Oct 98.7% / +4.2%); K = 10: **98.88% / +8.1%** (Oct 98.8% / +8.0%) |

Recovered rule: `rider_val[k+1, i] = 0.7 × max_j(−wait_dual[k, i, j])`, used exactly as October's price_serve does.
All candidates and results: `configs/octrec/stage*.json`, `raw_results/octrec/s*`, `experiments/octrec_table.py`.

## Status
All four October dev numbers are reproduced to within ~0.1 point, so this is a faithful reconstruction, but NOT a
byte-for-byte copy of the lost code. The next check runs it on October's own test seeds 1300–1319 (Parth's Mac;
decisions/octrec_plan.md). Fresh-seed confirmation would be a separate, new test.

## Result on October's test seeds 1300–1319 (Parth's Mac, 21 Nov 2026, 480 episodes, hashes verified)

| | Recovered code | October |
|---|---|---|
| Price-guided profit vs central | **99.12% [99.04, 99.19]** (−$1,096) | 99.13% (−$1,083) |
| Lost riders vs central | **+2.0%** [+1.5, +2.6] | +2.0% |
| vs reactive | +$17,919 | +$17,925 |
| Coordinator calls | 34% | 34% |
| Fix 1 bars F1-1..F1-4 | **ALL PASS** | all pass |

Verdict: **the recovered code reproduces the October result** (within $13 per episode, on a different machine).
The October 99.1% now has code and raw data behind it again. These seeds were October's test seeds, so this is a
reproduction, not a new confirmation; the fresh-seed test is decisions/octfresh_plan.md.

## Fresh-seed confirmation (seeds 1900–1919, never used before; Parth's Mac, 21 Nov 2026, preregistered decisions/octfresh_plan.md)

| | Recovered October agents |
|---|---|
| Profit vs central | **99.10% [99.05, 99.15]** |
| Lost riders vs central | **+2.3% [+1.8, +2.8]** |
| Coordinator calls | 34% |
| vs reactive | +$17,798 per episode |
| Fix 1 bars F1-1..F1-4 | **ALL PASS** |

**Verdict: confirmed.** The price-guided agents keep 99.1% of central profit on fresh seeds, with the coordinator on 34% of
steps. This replaces the rebuilt version (98.7%) as the price-guided result to quote.

## Shenzhen (fresh seeds 2000–2019, Parth's Mac, 24 Nov 2026; preregistered decisions/szpso_plan.md, plan pushed before the run)

| | Recovered October agents on Shenzhen | Rebuilt agents on Shenzhen (shenzhen_results.md) |
|---|---|---|
| Profit vs central | **98.18% [98.13, 98.23]** | 97.75% |
| Lost riders vs central | **−7.7% [−8.9, −6.5]** (fewer than central) | −8.2% |
| Coordinator calls | 34% | 34% |
| vs reactive | +$18,684 per episode | |
| Bars | calls PASS, **profit (≥ −1%) FAIL**, lost riders PASS, vs reactive PASS | SZ-2 FAIL |

**Verdict: the 99.1% does NOT carry over to Shenzhen.** The recovered agents keep 98.2% of central profit there (better
than the rebuilt 97.75%, but below the 99% bar) while losing 7.7% FEWER riders than the central planner. On Shenzhen the
zones serve more riders than the planner would, at a ~1.8% profit cost. Honest line: "99.1% in Brooklyn; 98.2% in
Shenzhen, where the agents also lose 8% fewer riders than central."
