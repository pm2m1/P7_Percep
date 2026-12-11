# Live demo

Two cities, eight demand shifts, five controllers, all on the real RL4AMOD simulator. Works offline: no internet,
no web fonts, standard-library Python server.

## Run it
```bash
cd P7_Percep          # your clone
source env.sh
python -W ignore demo/server.py
```
Open http://localhost:8007 in full screen (Ctrl+Cmd+F in Chrome on a Mac). It is laid out to fit one screen at
1920×1080, 1440×900 and 1280×720 with no scrolling. The previous version of the page is still at http://localhost:8007/v1.

## Before you present (5 minutes, on the venue projector)
1. `source env.sh` and start `python -W ignore demo/server.py` before your slot; leave the terminal open.
2. Open http://localhost:8007 in Chrome and go full screen (Ctrl+Cmd+F). Do not use browser zoom: the page scales
   itself on large screens (from 1760 px wide) and fits one screen from 1024×768 up.
3. Check the projector shows the whole page with no scroll bar, and that the gold "Ours" text is readable from the
   back row. If the room is bright, press D for the dark theme and compare.
4. Press T, let tour step 1 play to the end, check its result line appears, then press Escape.
5. Press 1–8 once each: every shift should load instantly. Press C: Shenzhen should load.
6. If you plan a live run, start one now on a throwaway seed and confirm the Run live status reaches 49/49.
7. Click once on the page background so no button keeps keyboard focus, then press Home. You are ready.
8. Backup if the laptop fails: open the "P7 Fleet Demo" artifact on claude.ai from any browser (needs internet;
   recorded episodes only, no live runs).

## Keys
| Key | Does |
|---|---|
| T | start or end the guided tour |
| N or Enter / P | next / previous tour step |
| Space | play or pause |
| ← → / Home / End | one step back or forward / start / end of the episode |
| 1–8 | choose a demand shift |
| C | switch city |
| R | end-of-episode results table |
| D | light or dark |

## What is on screen
- **Two maps, A vs B.** Pick any controller on each side (default: reactive rule vs our central planner). Zones are
  placed by travel time between them (the city files have no map coordinates). Number in a zone = idle cars;
  red disc = riders waiting (area ∝ count); arrows = empty cars sent to another zone, in that controller's colour;
  dashed amber ring = zone hit by the shift; red ring = that zone's detector raised an alarm. The badge says whether
  the planner ran this step ("Planner called", "Planner every step") or the zones acted alone.
- **Minute 45 callout**: when playback reaches the shift, a short note over the maps names what changed and where.
- **Riders lost so far** (right): all five controllers, live, with the change vs the reactive rule. Gold is ours.
- **Over time chart**: riders lost, profit or riders waiting, drawn up to the current minute. Hover for values,
  click to jump.
- **When zones called the coordinator**: one cell per 3-minute step for central, price-guided and event-triggered;
  red underline = detector alarm.
- **Results (R)**: profit, % of central profit, riders lost vs reactive, share of steps with a coordinator call,
  mean decision time.
- **Run live**: a brand-new episode on any seed, all five controllers in parallel on the real simulator
  (Brooklyn about 30–60 s, Shenzhen several minutes).

## The guided tour (T), about 3 minutes
Every number on the tour cards is computed in the page from the recorded episodes, except step 7, which quotes our
fresh-seed averages from `statistics/*.json`.
1. **Sudden surge, Brooklyn**, reactive vs ours: 2,788 vs 2,465 riders lost (−11.6%), $121k vs $145k.
2. **Strong baseline vs ours**: look-ahead alone earns $144k but loses 3,023 riders, +8.4% vs the reactive rule.
3. **Price-guided agents**: coordinator on 35% of steps, 98.8% of central profit in this episode.
4. **Event-triggered agents**: calls on 20% of steps before the shift, 100% after. In this one episode it beats
   central (100.4%); over 20 fresh seeds it keeps 99.06% with 2.1% more lost riders. The card says so.
5. **False spike**: the zones call at minutes 45 and 48, then drop back; ours loses 629 riders vs 948 (−33.7%).
6. **Shenzhen**: reactive 3,047, strong baseline 2,374, ours 2,077 riders lost.
7. **The evidence**: −16.5% lost riders vs the strong baseline (50 seeds), +0.30% profit; Shenzhen −8.6%;
   vs reactive +19.0% profit and −20.5% lost riders; price-guided 99.10%, event-triggered 99.06% of central profit.

## Where the data comes from
`demo/precompute.py` records one episode per shift and controller with our frozen experiment settings:
Brooklyn seed 1400 (raw_results/fix1r), Shenzhen seed 1700 (raw_results/shenzhen).
`python -W ignore demo/check_recorded.py` confirms all 40 recorded episodes that have a stored counterpart match it
exactly. `python -W ignore demo/check_engine.py` re-runs two episodes and must print `ENGINE MATCHES STORED EPISODES`
(exact on x86 Linux; on an Apple Silicon Mac within ~0.5%, see SETUP.md). One episode can differ from our averages
over 20–50 seeds; the tour says so where it matters.

To re-record on your own machine: `python -W ignore demo/precompute.py --city brooklyn --jobs 8` (about 3 min on a
Mac), then `--city shenzhen` (about 20 min).
