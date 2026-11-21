# October-replication check: rebuilt price-guided agents on the ORIGINAL October seeds 1300–1319 (21 Nov 2026)

## Why
October run (original code, seeds 1300–1319, x86 Linux; files lost, reported in submission/october_chat_transcripts/):
price-guided agents kept 99.13% of central profit (gap −$1,083, CI lower bound −0.96%), +2.0% lost riders, 34% calls,
+$17,925 vs reactive; central $124,296 and reactive $105,288 per episode (also the abstract's Minimum-Viable numbers).
November rebuild (code re-written from the written spec, seeds 1400–1419): 98.72% [98.63, 98.81].
The two intervals do not overlap. This run tells which explanation holds:
- the seed set (rebuilt code gives ~99.1% on 1300–1319), or
- an implementation difference (rebuilt code gives ~98.7% on 1300–1319 too).

## Design (frozen)
- Brooklyn, queue p = 0.3, all 8 regimes, seeds 1300–1319, policies final_qA, psm_K3, reactive from configs/fix1r/fresh.json
  (exactly the rebuilt Fix1-R configs). Runner experiments/run_v8.py via experiments/octrep_driver.sh.
- These seeds are NOT fresh: they are the October test seeds. This is a replication/diagnostic, not a new confirmatory test.
  It cannot upgrade any claim; it can only explain the 99.1 vs 98.7 difference and re-check the abstract's MVP dollars.
- Machine: Parth's Apple Silicon Mac (October and 1400–1419 runs were x86 Linux; per-episode cross-machine drift ~0.3%).

## Analysis (frozen)
experiments/analyze_octrep.py: analyze_fix1r.main unchanged (same statistics and Fix 1 bars), then:
- "REBUILT CODE REPRODUCES OCTOBER": the 95% CI of the psm−central profit gap (relative) contains −0.87% and not −1.28%;
- "REBUILT CODE DOES NOT REPRODUCE OCTOBER": contains −1.28% and not −0.87%;
- otherwise "INCONCLUSIVE" / "NEITHER". Also printed: central, reactive, gap, vs-reactive, calls, lost riders vs October.
Whatever comes out is reported in the changelog and abstract_vs_archive.md.

## Integrity
Hashed in decisions/octrep_plan.sha256 before the first episode; the driver refuses to run on any mismatch.
Pipeline dry run on dev seeds 20–21 (surge only) before freezing.
