# Equal-distribution baseline on the Minimum-Viable seeds (20 Nov 2026)

## Why
Abstract §4 says the planning agent beats rule-based baselines, "reactive and equal-distribution", on 20 fresh seeds.
The rebuilt fresh-seed test (fix1r) only ran reactive. This run closes the gap.

## Setup
- Brooklyn, queue environment p = 0.3, all 8 regimes, seeds 1400–1419 (n = 20), the same seeds as the stored fix1r
  run. New episodes are paired with the stored central-planner (`final_qA`) episodes.
- Preregistration: `decisions/ed_plan.md`, hashed before the first episode; hashes re-verified after the run.
- **Pre-run change (logged):** verbatim RL4AMOD equal-distribution (`ed`) failed its rebalancing LP on 10/50 steps
  in a dev-seed smoke test. It then makes no moves on those steps. `ed_fluid` uses the same rounding fix the reactive
  baseline already has (`floor(acc)`), and it is the primary baseline. Verbatim `ed` is reported too.
- Unit = seed (mean over 8 regimes). Two-sided 95% paired t-intervals, n = 20. 480 new episodes.

## Results

| Policy | Mean profit / episode | Mean lost riders | Rebalancing-LP failures |
|---|---|---|---|
| Central planner (`final_qA`, stored) | $125,029 | 1,136 | 0 |
| Reactive (re-run, identical to stored) | $105,031 | 1,429 | 0 |
| Equal-distribution, fair (`ed_fluid`) | $102,205 | 2,006 | 0 |
| Equal-distribution, verbatim (`ed`) | $99,571 | 2,161 | 1,665 steps (21%) |

| Central planner vs | Profit | Lost riders |
|---|---|---|
| **Equal-distribution (fair), 8 regimes** | **+22.3%** (CI +21.9 to +22.7) | **−43.4%** (CI −44.0 to −42.8) |
| **Equal-distribution (fair), surge** | **+23.7%** (+$27,756 [27,258, 28,254]) | **−33.1%** |
| Equal-distribution (verbatim), 8 regimes | +25.6% (CI +25.0 to +26.2) | −47.4% (CI −48.4 to −46.4) |

Central beats fair ED in every regime: profit +17% to +25%, lost riders −24% to −74%.

## Preregistered checks

| Check | Result |
|---|---|
| ED-1: central vs ED, 8 regimes, profit lower CI > 0 | ✅ PASS (+21.9%) |
| ED-2: central vs ED, 8 regimes, lost-rider upper CI < 0 | ✅ PASS (−42.8%) |
| ED-3: central vs ED, surge, profit lower CI > 0 | ✅ PASS (+$27,258) |
| Sanity: reactive re-run = stored, 160 episodes | ✅ PASS (max diff 0.0) |
| Sanity: conservation < 1e-6 | ✅ PASS (5.8e-12) |

## Reading
- The abstract's §4 claim is now backed on fresh seeds: the planner beats both rule-based baselines.
- Equal-distribution is the weaker baseline, below reactive: −2.7% profit [−3.7, −1.7], +40% lost riders.
  Reactive stays the baseline to quote in the MVP numbers. ED is the easy one.
- Suggested §4 wording: "beats reactive (+19% profit, −20.5% lost riders) and equal-distribution (+22% profit,
  −43% lost riders) on 20 fresh seeds".
