# Add-on screening plan: written 2026-10-21 BEFORE any add-on screening result (only one smoke episode per add-on was run)

## Setup
- **Base:** q2 = QueueAware-MPC (wait cost 4, p_plan 0.3) with the S3b solver fix (HiGHS IPM). Every add-on is compared with q2 on the same paired seeds.
- **Dev seeds:** 20-24 x 8 scenarios, Brooklyn. These are screening seeds already used in Stage 1.
- **Validation:** survivors go to fresh seeds 920-939 x 8 scenarios. These were checked unused before the run.
- **Unit and CIs:** unit = seed (mean over scenarios), 95% paired t-intervals.
- **Configs:** `configs/addons_v4.json`. **Runner:** `experiments/run_v4.py`, which is identical to run_v3 with no balking (test (a) in logs/test_v4_addons.log).

## Pass bars, fixed now. Screening PASS lets an add-on go to validation; validation uses the same bars.

**A. Look-before-you-leap** (lbl prior 0.5 and 0.3; ablation lbl_mean prior 0.5). Queue env p=0.3.
- PASS needs both:
  - Δ profit vs q2 ≥ +0.1% with paired CI lower bound > 0;
  - Δ abandonment ≤ +2%.
- Mechanism check, reported only: the gain should come from false_spike / wrong_forecast without a loss in surge.
- If lbl_mean is as good as the split version, the "two futures" claim is dropped in favour of the simpler mixed level.

**B. Censoring-corrected detection.** Balking env kappa=0.3 (queue env p=0.3).
- Candidate: cens with kappa_hat = 0.3 (correct) vs q2. Robustness: kappa_hat = 0.15 (mis-specified).
- PASS needs both:
  - Δ profit ≥ +0.1%, CI lower bound > 0;
  - Δ (abandoned + balked) < 0.
- The robustness variant must keep the same sign on both.
- Note: balking is a NEW environment feature. Results only hold "if riders balk like this"; they are reported separately from the main queue results.

**C. Multi-agent execution with event-triggered coordination** (K = 3, 5, 10 with event trigger; K=5 without event trigger as ablation). Queue env p=0.3.
- PASS (for any K) needs all of:
  - profit ≥ 99% of q2 (CI lower bound of Δ ≥ −1%);
  - Δ abandonment ≤ +2%;
  - coordinator syncs ≤ 50% of steps.
- Event triggering is claimed only if the event version beats K5_noevent at a similar sync count.

**D. Online patience learning** (pat vs q2, both p_plan 0.3 prior). Envs p=0.6 and p=0.15.
- In the p=0.3 env the two are identical by construction (fluid queue), so it is not run there.
- PASS needs all of:
  - Δ profit > 0 (CI > 0) in at least one mis-specified env;
  - Δ profit ≥ −0.1% in the other;
  - no abandonment increase above +5% without a profit gain.

## Decision rule
- An add-on joins the final method only if it passes BOTH screening and validation.
- Multiple add-ons: Holm across the passing contrasts at validation.
- If none pass, the final method stays QueueAware-MPC.
