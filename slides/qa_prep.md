# Q&A prep

> Only the questions requested so far are here. The full 15-question set from the brief is not yet written.

## In quiet regimes, alarm-triggering loses 19.8% more riders than a timer. Why?

The trigger *moves* coordinator calls; it doesn't add them. At the same overall budget (60% vs 58% of steps), it calls on 74% of steps during shifts but only about 21–23% when demand is calm, while the timer calls on 58% everywhere. So in calm periods the zones are coordinated far less often and lose more riders (stationary +14.4%, false spike +23.2%). Overall it still wins, with 4.8% fewer lost riders [−5.7, −4.0] at the same profit (+0.13%, not significant), because shifts are where most riders are lost. A minimum call rate in calm periods is the obvious fix, but we have **not tested it**. Also, in collapse (demand falls) the trigger loses 11.5% more riders than the timer, so it helps when demand rises, not when it falls.

Source: trigger_results.md, fresh seeds 1800–1819, preregistered.

## Why do you earn less profit than the strong baseline in false spike and wrong forecast?

When a shift turns out to be fake, the queue model has held cars back for riders who end up not needing them. That costs a little profit: −0.67% in false spike and −0.50% in wrong forecast, against the strong baseline, while we still lose 14.6% fewer riders in both. Over all 8 regimes profit is unchanged (+0.30%) and lost riders fall 16.5%.

Source: raw_results/confirm/c_queue_*, 50 fresh seeds 600–649; cross-checked against statistics/confirm_by_scenario.csv (false_spike −$809, wrong_forecast −$591 per episode).
