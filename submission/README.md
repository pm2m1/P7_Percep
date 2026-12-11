# Submission folder: what we submitted, and where each number is backed

- `submitted_abstract.pdf`: the Round 1 abstract as submitted (2 pages, "Cooperative Zone Agents and Queue-Aware Look-Ahead under Shifting Demand").
- `midway_report.pdf` / `.html`: the 1-page midway report (24 Nov 2026).
- `final_abstract_oct.md`, `abstract_design_prompt.md`, `../decisions/abstract_v2.md`: earlier drafts and the design prompt.
- `problem_statement.pdf`, `problem_selection_evidence.pdf`, `plan_of_action.pdf`, `prior_art_audit.pdf`: why we chose P7, the plan, the novelty/rules audit.

## Every abstract number → file → current (rebuilt) number

| Abstract section / claim | Abstract says | Backed by | Use now |
|---|---|---|---|
| §4 MVP, surge vs reactive | profit +21%, lost −11% | fix1r_results.md (claim 21) | +22.0%, −11.4% |
| §4 MVP, equal-distribution baseline | beaten on 20 fresh seeds | ed_results.md, statistics/ed.json (claim 26) | +22.3% profit, −43.4% lost riders; PASS |
| §4 MVP, 8 regimes | +18% ($124,296 vs $105,288), lost −19% | same | $125,029 vs $105,031, −20.5% |
| §5 Long horizon 12 h | lost −15.7%, profit +0.33%, −$824 heaviest block (fail) | gaps_results.md (claim 18, Oct) | unchanged |
| §7 Headline Brooklyn, 50 seeds | lost −16.5%, +$372 (+0.30%) | statistics/confirm_results.json (claim 6, Oct) | unchanged |
| §7 Sudden surge | lost −19%, profit +1.3% | raw_results/confirm/c_queue_* (Oct; recomputed 20 Nov: −18.95%, +1.34%) | unchanged |
| §7 Full-system replication | −16.3%, +0.32% | patience_results.md (claim 22) | −16.9%, +0.45% |
| §7 Shenzhen | −9.5%, +1.26% (S3b, n=10) | statistics/s3b_results.json; shenzhen_results.md (claim 25, n=20) | −8.6%, +1.32% |
| §7 Patience sweep | lost −13 to −21%, profit +1.06% to −0.47%, −0.72% never wait | patience_results.md (claim 23) | −13 to −21%, +1.26% to −0.47%, −0.70% |
| §7 Deadline patience | lost −20 to −22%, profit +0.9 to +1.3% | deadline_results.md (claim 24) | 3–12 min: −19 to −23%, +0.6 to +1.5% |
| §7 Price-guided agents | 34% calls, 99.1%, +2.0% lost | octrec_recovery.md, statistics/octfresh.json (claim 30; supersedes the rebuilt 98.7%, claims 19–20) | 34%, **99.10%**, +2.3%; all bars pass |
| §7 Price-guided, Shenzhen | (milestone 20 Nov) | statistics/szpso.json (claim 31; supersedes shenzhen_results.md 97.8%) | 34%, **98.2%** (fails ≥ 99%), −7.7% lost |
| §7 Event-triggered | 60% calls, 99.2%, +1.2% | statistics/gaps_m1.json (Oct, x86); statistics/trigger.json (fresh seeds 1800–1819, Mac) | 59.7%, **99.06%**, +2.1% (fresh) |
| §7 Decentralised learned | 0% calls, 97.75%, +23.4% | gaps_results.md (claim 18, Oct) | unchanged |
| §6 "stale service, not stale repositioning" | | fix1r_results.md (claim 20) | stale greedy +14.7% lost vs +2.2% |
| §8 LP p95 ≈ 3 s | | Fig D, raw_results/latency (claim 12) | Shenzhen p95 4.7 s (smoke test) |

Numbers that changed when rebuilt: price-guided 99.1% → 98.7% (rebuilt agents), then 99.10% again after the October agents were recovered and confirmed on fresh seeds (claim 30); deadline lower end −20% → −19% (3-min deadline).

## Decisions log (Nov 2026)
- 19–20 Nov: 23–27 Oct workspace (Fix 1 / Fix 2 originals) was lost. Decision: rebuild every abstract claim on new,
  never-used seeds with a hashed preregistration each time, rather than quote numbers we can no longer back.
- Rebuild order: price-guided agents (fix1r) → patience sweep + replication → deadline patience → Shenzhen.
- Each rebuild: bars written and SHA-256-hashed before the first episode; bars never relaxed; failures reported as is
  (F1-2 and SZ-2 fail the ≥99% profit bar).
- Shenzhen run covers both the 20 Nov and 1 Dec milestones (four policies on the same episodes).
- Container restarts (two on 20 Nov): partial regimes deleted and re-run from scratch, logged in logs/CHANGELOG.txt.
- Finals wording (updated 10 Dec): "price-guided agents keep 99.1% of central profit in Brooklyn and 98.2% in Shenzhen".
- 20 Nov: equal-distribution run added to close the last abstract gap; verbatim RL4AMOD ED fails its LP on 21% of
  queue-environment steps, so a fair floor(acc) version is the primary baseline (decided before any fresh episode).
- Milestones since: midway report and demo built 24 Nov (`submission/midway_report.pdf`, `demo/`); finals deck in `slides/`.

The full chat history is not in this archive. Every decision that changes a result is in `decisions/` (plans + hashes) and `logs/CHANGELOG.txt`.
