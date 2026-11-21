# October chat transcripts (23–27 Oct 2026): evidence for the lost Fix 1 / Fix 2 runs

These are the chat messages, pasted back by Parth on 21 Nov 2026, in which Claude reported the Fix 1 / Fix 2 runs of
23–27 Oct. The workspace that held their code, raw data and write-ups (fix1_results.md, a1_results.md, b1_results.md,
b2_results.md, b3_results.md, research_fixes_ideas.md) was reset; these transcripts are the only surviving record.

What they record (all reported by Claude at the time, from preregistered runs):
- Fix 1, A3 price-guided zone agents, fresh seeds 1300–1319: coordinator 34% of steps, 99.13% of central profit
  (−$1,083/episode; CI lower bound −0.96%), +2.0% lost riders, +$17,925 vs rule-based; all 4 bars passed.
- Fix 1 screens (dev seeds): A1 smarter call timing failed; diagnostic: stale SERVICE, not stale repositioning, causes most
  multi-agent loss; A4 learned agents + price-guided serving 98.8% / +3.7%; A2 branch-following no gain; ablation without
  the waiting-rider price 94.0% / +45%.
- Fix 2: B1 patience sweep (fresh): lost riders −12 to −20% at every give-up rate; −0.72% profit if riders never wait
  (failed the −0.5% safety bar); original Brooklyn result replicated (+0.32%, −16.3%). Post-hoc oracle: +0.07% [+0.02, +0.12].
  B2 realistic patience shapes (fresh seeds 1340–1349): hard 10-min deadline +1.29% / −22%; 5–10 min deadline +1.00% / −20%;
  wearing-out patience +0.94% / −20%; passed. B3 stopped early, no claim. B4 calibration argument (written).

Status in this repo: every number QUOTED IN THE SUBMITTED ABSTRACT was rebuilt on new fresh seeds (see
submission/abstract_vs_archive.md). The rebuilt price-guided result is 98.7% (seeds 1400–1419), not 99.13%.
Results NOT rebuilt (A4, the W ablation, the oracle check, wearing-out patience, the 5–10 min random deadline) have no
files behind them; cite them only as "earlier run, files lost", or not at all.
