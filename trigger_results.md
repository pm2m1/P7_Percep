# Trigger test: calling the coordinator at a detected shift vs on a timer (21 Nov 2026)

## Question
The event-triggered hybrid calls the fleet coordinator when a zone's shift detector alarms (or after 5 steps at the
latest). Does that timing matter, or would a timer that calls equally often do as well?

## Setup
- Brooklyn, queue environment p = 0.3, all 8 regimes, fresh seeds 1800–1819 (n = 20), 480 episodes.
- Machine: Parth's MacBook Pro (macOS 26.6, arm64, Python 3.11.16), all three policies on the same machine.
- Policies (identical code except the call schedule; `tests/test_timer_equivalence.py`):
  - `ma_event`: event-triggered hybrid (stored spec `C_ma_K5`);
  - `ma_timer`: same, coordinator called at evenly spaced steps at the event version's measured rate (frozen rule);
  - `final_qA`: central planner every step (reference).
- Preregistration: `decisions/trigger_plan.md`, hashed before the first episode; the driver checked the hashes on start.
- Unit = seed (mean over 8 regimes). Two-sided 95% paired t-intervals, n = 20.
- 0 solver failures for every policy. Conservation < 1e-6.
- Independent check: the analysis re-run in the cloud workspace on the Mac's raw files gives the same statistics
  (max relative difference 5e-14, same bars and verdict).

## Call budget

| | Calls per step | Where the calls go |
|---|---|---|
| Event-triggered | 0.597 | 74% of steps in shift regimes, 21–23% in quiet ones (stationary, false spike) |
| Timer | 0.580 | 58% everywhere, by construction |

The event version made about 0.85 more calls per 50-step episode (within the frozen 0.02-per-step tolerance).

## Results: event vs timer

| Regimes | Profit | Lost riders |
|---|---|---|
| **All 8** | **+0.13%** (CI −0.01 to +0.28), not significant | **−4.8%** (CI −5.7 to −4.0) |
| Shift regimes (6) | +0.69% (CI +0.57 to +0.81) | −7.5% (CI −8.3 to −6.7) |
| Quiet regimes (2) | −1.62% (CI −1.88 to −1.37) | +19.8% (CI +17.6 to +22.1) |

By regime (event vs timer):

| Regime | Event calls | Profit | Lost riders |
|---|---|---|---|
| surge | 74% | +2.3% | **−14.9%** |
| wrong_forecast | 74% | +0.4% | −7.2% |
| shock_drift | 74% | +0.4% | −6.6% |
| drift | 63% | +0.1% | −4.1% |
| correlated | 74% | +0.4% | −3.4% |
| collapse | 74% | +0.4% | **+11.5%** |
| stationary | 21% | −0.8% | +14.4% |
| false_spike | 23% | −2.4% | +23.2% |

| vs central planner (every step) | Profit kept | Lost riders |
|---|---|---|
| Event-triggered (60% calls) | 99.06% | +2.1% |
| Timer (58% calls) | 98.93% | +7.3% |

## Preregistered checks

| Check | Result |
|---|---|
| TR-1: event loses fewer riders (upper CI < 0) | ✅ PASS (−4.0%) |
| TR-2: event earns more (lower CI > 0) | ❌ not met (−0.01%) |
| TR-3: no significant harm on the other metric | ✅ PASS |
| Budget matched, conservation, 160 episodes per policy | ✅ PASS |
| **Verdict** | **TRIGGER EARNS ITS PLACE** |

## Reading
- **At the same coordination budget, calling at detected shifts loses 4.8% fewer riders than a timer, at the same profit.**
  It cuts the extra lost riders vs the central planner from +7.3% to +2.1%, about two thirds of the gap.
- The trigger works by **moving calls**: few calls while demand is calm, many when it shifts. That is why it wins in shift
  regimes (−7.5% lost riders, +0.7% profit) and loses in quiet ones (+19.8% lost riders, −1.6% profit): there it calls
  ~21% of the time against the timer's 58%.
- Profit is a tie overall (+0.13%, CI just touching zero). Do not claim the trigger earns more.

## Lines for the finals
- "With the coordinator on 60% of steps, calling it when a zone detects a shift loses 4.8% fewer riders than calling it
  on a timer, at the same profit, on 20 fresh seeds."
- "The trigger spends coordination where it matters: 74% of steps during shifts, about 20% when demand is calm."

## Weak spots (for Q&A)
- In calm periods the event version is worse than the timer (+19.8% lost riders). It calls rarely there by design.
  A natural fix (floor of calls in calm periods) is NOT tested; don't claim it.
- **collapse (demand falls):** the event version calls 74% of the time and still loses 11.5% MORE riders than the timer
  (profit +0.4%). The trigger helps most when demand rises (surge −14.9%), not when it falls.
- The event version used ~0.85 more calls per episode than the timer (1.7% of steps). Within the frozen tolerance, and far
  too small to explain −4.8% lost riders, but a judge may ask.
- Run on an Apple Silicon Mac; the October event-triggered numbers (99.2%, +1.2%, seeds 950–969) came from x86 Linux.
  Different seeds and machine; both round to "about 99% of central profit".
