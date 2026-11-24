# Submitted abstract vs. what the archive backs (checked 20 Nov 2026)

## ✅ MATCHES: same number, backed by a stored file

| Abstract § | Claim | Abstract | Archive | File |
|---|---|---|---|---|
| 7 | Headline Brooklyn, 50 fresh seeds: lost riders | −16.5% | −16.5% | statistics/confirm_results.json |
| 7 | Headline: profit | +0.30%, +$372 | +0.30%, +$372 | same |
| 7 | 97.5% Bonferroni CIs | −16.8 to −16.1%; +$311 to +$433 | −16.8 to −16.1%; +$311 to +$433 | same |
| 7 | Sudden surge | lost −19%, profit +1.3% | −18.95%, +1.34% | raw_results/confirm/c_queue_* |
| 7 | Shenzhen (re-preregistered, IPM solver) | −9.5%, +1.26% | −9.5%, +1.26% | statistics/s3b_results.json |
| 7 | Event-triggered agents | 60% calls, 99.2%, +1.2% | 60%, 99.2%, +1.2% (Oct, x86). Fresh replication 21 Nov (Mac, seeds 1800–1819): 59.7%, 99.06%, +2.1% | statistics/gaps_m1.json; trigger_results.md |
| 7 | Fully decentralised learned agents | 0% calls, 97.75%, +23.4% | 0%, 97.75%, +23.4% | gaps_results.md |
| 7 | Patience: lost-rider cut over 60 → 3.75 min mean | 13–21% | 13.8–21.1% | patience_results.md |
| 7 | Patience: −0.47% at 3.75 min | −0.47% | −0.47% | same |
| 7 | Deadline patience: upper end | −22%, +1.3% | −22.5%, +1.4–1.5% | deadline_results.md |
| 5 | 12-hour day: lost riders, profit | −15.7%, +0.33% | −15.7%, +0.33% | gaps_results.md |
| 5 | 12-hour day: failed block | −$824 | −$824 | same |
| 3/7 | Price-guided coordinator calls | 34% | 34% | fix1r_results.md |
| 6 | Stale service, not stale repositioning, causes most multi-agent loss | claim | Direct diagnostic re-run on fresh seeds 24 Nov: fresh service closes 80% of the lost-rider gap, fresh repositioning 22% (CONFIRMED) | auditfix_results.md (claim 32) |
| 8 | LP p95 ≈ 3 s vs 180 s step | ≈ 3 s | ≈ 3 s (Brooklyn) | raw_results/latency, Fig D |
| fig | 14 zones / 1,498 vehicles; 17 zones / 1,819 vehicles | | same | final_report.md |
| 8 | Milestone 20 Nov: price-guided agents on Shenzhen | promised | done: rebuilt 97.75%; recovered (the 99.1% agents) 98.18%, −7.7% lost riders; profit bar fails both times | shenzhen_results.md; octrec_recovery.md |
| 8 | Milestone 1 Dec: Shenzhen re-run on full system | promised | done early: −8.6%, +1.32% | shenzhen_results.md |
| 4 | Planner beats equal-distribution on 20 fresh seeds | claim | +22.3% profit, −43.4% lost riders (all 3 bars PASS) | ed_results.md (claim 26) |

## ⚠️ DOESN'T MATCH EXACTLY: original run lost, rebuilt on fresh seeds, number differs

| Abstract § | Claim | Abstract | Rebuilt | Matters? |
|---|---|---|---|---|
| 7 | **Price-guided profit vs central** | **99.1%** | **98.7%** | **YES. 99.13% was a real preregistered run (seeds 1300–1319, all 4 bars passed), but its files were lost; only the chat transcript survives (submission/october_chat_transcripts/). The rebuild from the written spec on seeds 1400–1419 gives 98.7% and fails the 99% bar. Lead with 98.7%; mention 99.1% only as the original run. On October's own seeds the rebuild gives 98.78%, so the gap was the lost code. **21 Nov: October code recovered (octrec_recovery.md); on seeds 1300–1319 it gives 99.12% [99.04, 99.19], +2.0%, all 4 bars PASS = October reproduced.** **Fresh seeds 1900–1919: 99.10% [99.05, 99.15], +2.3%, all 4 bars PASS. 99.1% is confirmed again; quote it.** |
| 7 | Price-guided lost riders vs central | +2.0% | +2.2% | No (within noise) |
| 7 | Full-system replication, 10 new seeds | −16.3% [−17.3, −15.4], +0.32% | −16.9% [−17.8, −15.9], +0.45% | No (slightly better) |
| 7 | Patience: profit at 60-min mean | +1.06% | +1.26% | No (better) |
| 7 | Patience: profit if riders never wait | −0.72% | −0.70% | No |
| 7 | Deadline patience: lower end | −20%, +0.9% | −18.7%, +0.59% (3-min deadline) | Minor. Say "19–23%, +0.6 to +1.5%" |
| 4 | MVP surge vs reactive | +21% profit, −11% lost | +22.0%, −11.4% | No |
| 4 | MVP 8 regimes | +18% ($124,296 vs $105,288), −19% | +19% ($125,029 vs $105,031), −20.5% on fresh seeds; on the ORIGINAL seeds 1300–1319: $124,306 vs $105,291 (octrep_results.md) | No: reproduced to within $10 |

| 4 | "Most of this gain is look-ahead MPC itself" | claim | Profit: 98% of the gain (holds). Lost riders: only 17%; plain look-ahead loses +10.1% MORE riders than reactive in a surge (fresh seeds 2100–2119) | auditfix_results.md (claim 32). Say "most of the profit gain" |

## ❌ NOT BACKED as written

None. The one gap (equal-distribution on fresh seeds) was closed on 20 Nov: see ed_results.md.

## Lines to use from now on
- "Look-ahead MPC gives 98% of the profit gain but alone loses 10% more riders than reactive in a surge; our queue model delivers 83% of the lost-rider gain."
- "Refreshing only service closes 80% of the multi-agent lost-rider gap; refreshing only repositioning closes 22%."
- "Price-guided agents keep 99.1% of central profit with the coordinator on 34% of steps (fresh seeds, all pass bars met)." Shenzhen (recovered agents, fresh seeds 2000–2019): 98.2% of central profit, fails the 99% bar, but 7.7% FEWER lost riders than central. Say "99.1% in Brooklyn, 98.2% in Shenzhen".
- "Deadline-style patience (3–12 min max wait): 19–23% fewer lost riders, +0.6% to +1.5% profit."
- "Full system replicates on fresh seeds: −16.9% lost riders, +0.45% profit."
- "Shenzhen, 20 fresh seeds: −8.6% lost riders, +1.32% profit."
- "At the same coordination budget (60% of steps), calling the coordinator when a zone detects a shift loses 4.8% fewer riders than a timer, at the same profit."
- "Beats reactive (+19% profit, −20.5% lost riders) and equal-distribution (+22% profit, −43% lost riders) on 20 fresh seeds."

## Non-numeric parts of the abstract
| Item | Status |
|---|---|
| Citations: Tresca 2025, Zhang 2016, Tsao 2018 | In prior_art_audit.pdf / literature/novelty_audit.md |
| Citations: Li, Dimakis & Courcoubetis 2025 (arXiv 2504.02346); Hayashi & Sakurama 2023 (IET CTA); Gama et al. 2022 (arXiv 2012.14906) | Exist (checked online 20 Nov). Their novelty reading came from the lost 23–27 Oct literature notes; not re-documented here |
| Greedy fallback for the LP | In code (policies/policies_v3.py) |
| 10 Nov milestone: live dashboard pipeline (Bibek) | NOT in this archive; status unknown |
| 8 Dec: two-city demo frozen | Future work |
| Team bios (Rutgers internship, IEEE KST 2025 paper, FastAPI/Docker/Triton) | Personal facts; not something an archive can back |
