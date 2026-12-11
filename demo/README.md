# Live demo

Two cities, eight demand shifts, five controllers, all on the real RL4AMOD simulator. Works offline.

## Run it
```bash
cd P7_Percep          # your clone
source env.sh
python -W ignore demo/server.py
```
Open http://localhost:8007. Recorded episodes load instantly. **Run live** starts a brand-new episode (any seed) for all
five controllers in parallel: Brooklyn takes about 30–60 s, Shenzhen several minutes (its planner needs a few seconds per step).

Keys: Space = play/pause · ← → = step · 1–8 = choose a shift.

## What is on screen
- **Two maps, A vs B.** Pick any controller on each side (default: reactive rule vs our central planner). Zones are placed
  by travel time between them (the city files have no map coordinates). Red disc = riders waiting (area ∝ count),
  blue number = idle cars, arrows = empty cars sent to another zone, dashed amber ring = zone hit by the shift,
  purple ring = that zone's detector raised an alarm. The badge says whether the coordinator planned this step or the
  zones acted alone.
- **Chart:** riders lost / profit / riders waiting over time for all five controllers. Hover for values, click to jump.
- **Coordinator calls:** one cell per 3-minute step, for central (every step), price-guided (every 3rd) and
  event-triggered (on alarms or every 5 steps).
- **End-of-episode table:** profit, % of central profit, riders lost vs reactive, share of steps with a coordinator call,
  mean decision time.

## Where the data comes from
`demo/precompute.py` records one episode per shift and controller with our frozen experiment settings:
Brooklyn seed 1400 (raw_results/fix1r), Shenzhen seed 1700 (raw_results/shenzhen). These are the same episodes as in our
stored results: `python -W ignore demo/check_engine.py` re-runs two and must print `ENGINE MATCHES STORED EPISODES`
(exact on x86 Linux; on an Apple Silicon Mac within ~0.5%, see SETUP.md). One episode can differ from our averages over
20–50 seeds; say so if asked.

To re-record on your own machine: `python -W ignore demo/precompute.py --city brooklyn --jobs 8` (about 3 min on a
Mac), then `--city shenzhen` (about 20 min).

## Suggested 3-minute walkthrough (numbers are from the recorded Brooklyn episodes, seed 1400)
1. **Sudden surge (key 2), reactive vs central.** Press play. At minute 45 two zones jump to 3x and their detectors
   alarm (purple rings). By the end the reactive rule has lost 2,788 riders and made $121k; our planner lost 2,465
   (−11.6%) and made $145k.
2. **Switch side A to the strong baseline** (same look-ahead, no rider queue). It earns almost as much as our planner
   ($144k) but loses MORE riders than the reactive rule (3,023, +8.4%). This is the point of our queue model: look-ahead
   alone chases profit; modelling the waiting riders is what cuts lost riders.
3. **Switch side B to price-guided agents.** The badge flips between "Coordinator planning" and "Zones acting alone";
   the call strip shows a call on about a third of steps (35%), and profit stays at 98.8% of central.
4. **Event-triggered agents.** The call strip is sparse before the shift and fills in after the alarms at minute 45
   (76% of steps in this episode; 60% on average over 20 seeds).
5. **False spike (key 6).** Two zones spike to 4x for 6 minutes, then return to normal. Watch the event-triggered call
   strip: the zones alarm at minutes 45 and 48, call the coordinator twice, then drop back to every 5th step (22% of
   steps overall). Our central planner still loses a third fewer riders than the reactive rule (629 vs 948).
6. **Shenzhen.** Same controllers, same settings, a different city.
7. If there is time: **Run live** with a seed a judge picks, to show it is a real simulation, not a video.

If a judge notices that event-triggered agents beat central in one episode (surge: 100.4% of central profit): single
episodes vary; over 20 fresh seeds event-triggered keeps 99.1% of central profit.
