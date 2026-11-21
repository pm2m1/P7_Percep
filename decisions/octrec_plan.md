# Recovered October code on the October test seeds 1300–1319 (planned 21 Nov 2026)

## Why
October reported 99.13% of central profit (+2.0% lost riders, 34% calls) on seeds 1300–1319; the rebuild gave 98.78% on
the same seeds. The October code has been recovered (`octrec_recovery.md`): serving rule verbatim, price mapping identified
on DEV seeds only and validated on all four October dev numbers. This run checks it on October's test seeds.

## Design (frozen)
- Brooklyn, queue p = 0.3, all 8 regimes, seeds 1300–1319; `final_qA`, `psm_K3` (= recovered October agents, kind `pso`,
  configs/octrec/oct_test.json), `reactive`. Runner experiments/run_oct.py via experiments/octrec_driver.sh. Parth's Mac.
- These seeds are NOT fresh (October test seeds). This checks the recovery; it is not a new confirmatory test.

## Analysis (frozen): experiments/analyze_octrec.py (analyze_fix1r unchanged, then the October comparison)
- "RECOVERED CODE REPRODUCES OCTOBER (99.1%)": the 95% CI of the price-guided profit gap contains −0.87% and not −1.28%.
- "RECOVERED CODE DOES NOT REPRODUCE OCTOBER": contains −1.28% and not −0.87%. Otherwise INCONCLUSIVE / NEITHER.
- Fix 1 bars F1-1..F1-4 printed as a check.

## Integrity
Hashed in decisions/octrec_plan.sha256 before the first episode on 1300–1319; the driver refuses to run on a mismatch.
Pipeline dry run on dev seeds 20–21 (surge) before freezing.
