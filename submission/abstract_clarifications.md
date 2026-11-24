# Clarifications to the submitted abstract (24 Nov 2026)

The submitted Round-1 abstract cannot be edited. These are the points where it is less precise than our evidence.
Use this wording in the midway report, the slides and Q&A.

| # | Abstract says | What is accurate | Status |
|---|---|---|---|
| 1 | §4: "Most of this gain is look-ahead MPC itself (prior work)" | True for **profit only**: plain look-ahead gives 98% of our profit gain. For **lost riders** it gives only 17% [12, 21] of the gain, and on its own it loses MORE riders than the reactive rule (Brooklyn surge +10.1% [+8.9, +11.3]; shock+drift +14.1%). The queue model delivers ~83% of the lost-rider gain. | TESTED 24 Nov, fresh seeds 2100–2119 (auditfix_results.md, claim 32). Say "most of the **profit** gain" |
| 2 | §6: "show that stale service, not stale repositioning, causes most multi-agent loss" | Accurate as written. Diagnostic recovered and re-run on fresh seeds: refreshing only service closes 80% of the lost-rider gap to central (99.48%, +3.6%); refreshing only repositioning closes 22% (98.78%, +13.7%); both stale 98.29%, +17.7%. | CONFIRMED 24 Nov (auditfix_results.md, claim 32) |
| 3 | §7 table: "Fully decentralised learned agents: 0% calls, 97.75%, +23.4%" | Numbers correct, but the agents **failed their preregistered check** (M1b: lost riders ≤ +10% vs central; got +23.4%). | Say "failed its check" whenever the row is shown |
| 4 | Architecture page: event-triggered zones "serve own queue (FIFO)" | Between coordinator calls, event-triggered zones serve their riders **highest fare first** across destinations (`greedy_match`, policies_v4.py:121). Within one origin–destination pair the oldest riders are served first. | Wording only; results unchanged |
| 5 | §8 risk: "compute savings from fewer calls are unmeasured" | Now measured (trigger run, Parth's Mac): mean decision time 328 ms (event-triggered, 60% calls) vs 550 ms (central); p95 643 vs 660 ms. | Measured; raw_results/trigger/* |
| 6 | §7 rebuilt numbers | Replication −16.9% / +0.45% (abstract −16.3% / +0.32%); patience profit +1.26% … −0.70% (abstract +1.06% … −0.72%); deadline patience 19–23% fewer lost riders, +0.6% to +1.5% (abstract 20–22%, +0.9% to +1.3%). | Quote the rebuilt numbers |
| 7 | §7 table: price-guided 99.1% | Brooklyn: confirmed on fresh seeds (99.10%). Shenzhen: 98.2% (fails the 99% check) with 7.7% fewer lost riders than central. | Say "99.1% in Brooklyn, 98.2% in Shenzhen" |
| 8 | §8 milestone: "10 Nov, live dashboard pipeline" | Not delivered. | Demo in progress (freeze 8 Dec) |
