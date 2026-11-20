# Add-on deep dive: A, B, C, D on top of QueueAware-MPC (2026-10-22)

## Protocol
- **Base:** q2 = QueueAware-MPC (wait cost 4, p_plan 0.3) with the IPM solver fix.
- **Seeds:** screening on dev seeds 20-24 × 8 scenarios; validation on FRESH seeds 920-939 × 8 scenarios.
- **Frozen in advance:** pass bars, configs, code and the analysis script were hashed before results (`decisions/addons_screening_plan.md` + `.sha256`).
- **Statistics:** unit = seed, 95% paired t-intervals; Holm across validated add-ons.

| Add-on | Screening (dev) | Validation (fresh) | Verdict |
|---|---|---|---|
| **A. Look before you leap**: weight the post-alarm demand level by P(shift is real), updated each step by a Poisson likelihood ratio | blended version: +$128 (+0.10%) [19, 237] PASS; scenario-split versions FAIL | **+$152 (+0.12%) [74, 231]**, abandonment +0.1%, positive in 8/8 scenarios, Holm p = 0.0014 | **PASS**: joins the method |
| **B. Hidden-demand correction** (balking environment, κ=0.3) | +$164 (+0.13%) [16, 311] PASS | +$68 (+0.06%) [8, 128]; lost riders −19 [−23, −15] (−2%) | **FAIL** (below the +0.1% bar): real but small |
| **C. Multi-agent execution, event-triggered** | −0.5% to −0.95% profit; coordinator still needed on 56-66% of steps; no-trigger version −1.8% and +17% abandonment | not run | **FAIL** |
| **D. Online patience learning** | p=0.6 env: +$431 [293, 569]; p=0.15 env: −$1,017 [−1127, −908] | not run | **FAIL** |

## What each result means
- **A works, but not the way first pitched.**
  - Splitting scenarios into "real" and "false alarm" futures did NOT pass. What works is one blended demand level, weighted by how likely the shift is real.
  - It removes QueueAware-MPC's weak spots on fresh seeds: false spike +$474, wrong forecast +$22 (both were losses before), surge +$240.
  - Honest novelty: it is close to Bayesian model averaging between pre- and post-change levels. Our earlier BOCPD estimator did something similar and lost. The difference is that A only opens the hypothesis after a CUSUM alarm, tests it against the pre-alarm level, and restores that level when the alarm is refuted. Novelty is about 3–3.5, not 4.
- **B helps riders but not profit enough.**
  - Correcting for riders who never book cuts lost riders ~2% and is robust to a wrong correction rate.
  - The profit gain shrank from +0.13% (dev) to +0.06% (fresh), so it is below the bar.
  - It also needs a new simulator feature. Do not pitch it as a result. It could be mentioned as future work.
- **C shows decentralising execution is costly here.** Zone agents following a stale plan lose 0.5–1% even when re-planning on 3 of every 5 steps. The shift trigger matters a lot (−1.8% → −0.7% at K=5), but not enough. **The multi-agent requirement still needs an honest framing, not this mechanism.**
- **D shows that knowing true patience is not the same as planning best with it.** With patient riders, the learned rate makes the planner defer service and lose $1k per episode. The fixed 30% assumption plus the wait cost is the better planning setting.

## Final method
QueueAware-MPC + A (hypothesis-weighted shift level).

Fresh-seed effect of A on top of QueueAware-MPC: +0.12% profit, with no change in abandonment, and positive in every scenario.

## Rubric effect, honest estimate
- **Innovation:** 3 → ~3.5. It adds a shift-specific mechanism, but the effect is small and the idea is close to Bayesian averaging.
- **Problem understanding:** 4 → ~4.5. The method now handles false alarms, which is the core of "demand shifts unpredictably".
- **Weighted total:** ~4.2 → ~4.35. Not 4.5. **Nothing tested here fixes the "multi-agent" fit.**
