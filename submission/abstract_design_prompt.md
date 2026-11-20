# TASK: Design and write our Round 1 abstract (IIT Bombay × Optiver Perceptron Hackathon 2026, Problem 7)

You are acting as:
- an IIT Bombay professor who judges multi-agent systems and optimisation;
- an Optiver quantitative researcher who judges originality and rigour;
- a scientific writer;
- a skeptical reviewer who removes any unsupported claim.

**Goal:** produce a submission-ready, technically accurate and persuasive abstract (600–900 words), plus a separate one-page architecture diagram. Lay both out as clean A4 pages.

This is a writing and design task, not a research task. Every number you may use is in the **Verified Evidence Pack (Section 6)**. Do not compute, estimate, round differently or invent any other number, result, theorem, citation or capability. If something is not in this prompt or the attached official PDF, leave it out.

Attached: the official PDF `Perceptron_Hackathon_by_optive_PS.pdf`. It is the authority for all rules.

---

## 1. Official rules (from the PDF)

**Topic**
- Theme 4: Agents That Compete, Cooperate, and Adapt.
- Problem 7: Splitting a Shared Resource When Demand Keeps Changing.

**Problem statement**
- *Context:* "Delivery fleets, compute clusters, or robot swarms must divide limited resources among agents while demand shifts unpredictably."
- *Challenge:* "Build a multi-agent system that reallocates resources as demand shifts, using some form of look-ahead rather than a fixed static policy."
- *Minimum viable:*
  - (1) implement a rule-based baseline allocator;
  - (2) build one agent (RL or planning-based) that outperforms it when demand suddenly shifts.
- *Stretch goals:*
  - (1) handle both an abrupt shock and a gradual drift in the same run;
  - (2) evaluate over long horizons, not just short episodes.

**Format**
- 600–900 words (aim for 800–850, headings included), roughly 1–1.5 pages.
- One optional 1-page architecture diagram, which does not count toward the word limit.
- Round 1 is judged on the plan. Results are allowed as evidence of readiness.

**Rubric:** Problem Understanding 20%, Technical Soundness & Feasibility 25%, Innovation/Novelty 20%, Clarity 10%, Evaluation Rigour 15%, Team Fit 10%. Scale: 5 = precise, deep, clearly feasible, original; 4 = solid with minor gaps; 3 = adequate but generic.

**Rule 4:** "Solutions must be original and not protected by patents, copyrights, or publications."
- Use original wording.
- Credit published methods briefly, e.g. "(Zhang et al., 2016)".
- Claim as ours only what Section 7 lists.

**Logistics**
- Max 3 members per team; we are 2.
- Only the team leader submits, once, on techfest.org, before **31 Oct 2026**.
- Shortlist 10 Nov; midway 1-page report 1 Dec; finals 15–18 Dec need a working demo.
- Only 25–30 teams are shortlisted across all 10 problems.

---

## 2. Required structure: use exactly these 8 headings, in this order

| # | Heading | Target words |
|---|---|---|
| 1 | Problem & Theme chosen | 65–75 |
| 2 | Understanding of the challenge | 85–95 |
| 3 | Proposed approach | 160–180 |
| 4 | Minimum Viable | 90–105 |
| 5 | Stretch ambitions | 70–90 |
| 6 | Novelty / differentiation | 100–115 |
| 7 | Evaluation plan | 135–150 |
| 8 | Feasibility and Risks | 85–100 |

Add a title line above section 1, plus team names and institution. Do not add other sections.

---

## 3. The core story (what the abstract must make a reviewer understand)

1. **The shared resource** is a limited fleet of idle vehicles (Brooklyn: 1,498 vehicles across 14 zones). It must be split between zones while demand shifts unpredictably.
2. **The crux:**
   - Moving an empty vehicle takes 10–30 minutes, so every allocation is a bet on future demand.
   - When demand shifts, riders queue exactly where vehicles cannot arrive in time; they wait a few minutes and then give up.
   - A false alarm sends vehicles to the wrong place.
   - So the planner must (a) detect shifts quickly, (b) judge how likely a detected shift is real, and (c) account for the queues a shift creates.
3. **Waiting riders vs demand shifts.** The abstract must be about adapting to demand shifts. Waiting and abandonment are how shifts hurt service, not a separate topic.
   - Evidence: the queue-aware planner's profit gain is largest in surge (+$1,908) and correlated-rise (+$1,422) regimes and about zero in stationary demand (−$17).
4. **Who the agents are:**
   - 14 zone agents plus 1 look-ahead coordinator.
   - Vehicles are the shared resource, not decision-makers. Riders are demand, with a fixed behaviour model.
   - All agents share one goal (fleet profit and fewer lost riders), so they cooperate. Nobody owns vehicles.

---

## 4. The system (describe exactly this, nothing more)

**Simulator**
- RL4AMOD, an open-source mobility-on-demand simulator from the Stanford Autonomous Systems Lab, macroscopic city model.
- Real trip data:
  - Brooklyn: 14 zones, 1,498 vehicles;
  - Shenzhen Downtown West: 17 zones, 1,819 vehicles.
- 3-minute control step. A standard run is 50 steps (2.5 h).
- Our additions:
  - a vehicle-conservation fix;
  - an open HiGHS LP solver replacing a commercial one;
  - a validated **waiting-passenger queue**: unserved riders stay queued (first-in-first-out) and abandon with probability p = 0.3 per 3-min step. This is a modelling assumption, not measured data. With p = 1 it reproduces the original simulator exactly.
- Eight reproducible demand regimes injected into real demand: stationary, local surge, zone collapse, gradual drift, shock + drift, false spike, wrong forecast, correlated multi-zone rise.

**Zone agents (one per zone)**
- *Observe locally:* idle vehicles, waiting riders, new requests against the historical profile, inbound vehicles.
- *Run their own* two-sided Poisson CUSUM change detector.
- *After an alarm,* update the probability that the shift is real, using a Poisson likelihood ratio of new observations against the pre-alarm level.
- *Report* the confidence-weighted demand level: p·new + (1−p)·old.
- *Serve* their own waiting riders.

**Look-ahead coordinator: QueueAware stochastic MPC**
- A time-expanded network linear program over a 20-step (60 min) horizon with 5 demand scenarios.
- Models idle vehicles, vehicles in transit with travel delays, empty-vehicle repositioning cost, passenger trips, and backlog variables: q(t+1) = (1−p)(q(t) + arrivals − served), with a waiting penalty.
- Maximises expected profit. Re-solved every step (receding horizon), first-step decision applied.
- Solver: HiGHS interior point; decision time p95 ≈ 3 s in Brooklyn and ≈ 5 s in Shenzhen, against a 180 s control step.
- Fallback: if no solution is found, greedy local service with no repositioning.

**Coordination modes**
- **Central (headline results):** the coordinator plans every step.
- **Event-triggered hierarchical:** zone agents act on their own (serve local riders and follow their part of the last plan, scaled to their idle vehicles). They call the coordinator when any zone's detector alarms, or every 5 steps.
- Present the proposed multi-agent architecture as **"cooperative zone agents with event-triggered look-ahead coordination."** Explain:
  - what agents observe, decide and communicate;
  - when the coordinator steps in;
  - why vehicle-flow coupling between zones (a vehicle sent to one zone is unavailable to another for 10–30 min) makes coordination valuable.
- **Do not say:** fully decentralised, autonomous bidding, independent ownership, incentive-compatible, provably optimal.

**Rule-based baseline**
- Reactive allocator: rebalances idle vehicles in proportion to the last 3 steps' demand.
- Equal-distribution allocator.

---

## 5. Which result belongs to which method (do not mix them)

| Method | Results that belong to it |
|---|---|
| QueueAware-MPC (central) | Brooklyn primary test, Shenzhen S3b, 12-h test |
| + confidence weighting ("A") | Its own small validation result only |
| Event-triggered hierarchical | Its own comparison only (QueueAware without A) |
| Fully decentralised learned zone agents | Tested comparison, **not the proposed controller** |
| Zone auction (competitive market) | Tested and rejected; dev-seed screening only |

---

## 6. Verified Evidence Pack (the only numbers you may use)

- **Statistics:** paired comparisons on identical demand traces; unit = seed (mean over regimes); 95% CIs unless noted.
- **Protocol:** "Preregistered" means pass bars and analysis code were hashed before the fresh-seed runs.

**E1. Brooklyn primary test (preregistered).** QueueAware-MPC vs tuned CUSUM stochastic MPC, queue environment, 50 fresh seeds × 8 regimes (800 episodes).
- Abandoned requests: **−16.5%** (97.5% CI −16.8 to −16.1).
- Profit: **+0.30%** (+$372 per episode; 97.5% CI +$311 to +$433).
- Service: +2.4 pp overall, +2.9 pp in shock zones, +6.4 pp worst-zone.
- Integrity: 0 solver failures.
- It also beats the best service-weighted tuning of the baseline on both axes: +$819 profit and fewer abandonments.

**E2. Shenzhen.**
- With the original simplex solver settings the test **failed**: the solver timed out at 91% of steps.
- After diagnosing it, a new preregistration on fresh seeds (10 seeds × 8 regimes) with the interior-point solver gave:
  - abandoned requests **−9.5%** (CI −10.0 to −8.9);
  - profit **+1.26%** (+$2,056; CI +$1,959 to +$2,154);
  - 0 solver failures.
- The interior-point solver is now the default for the queue LP.
- Say it in one honest clause: "after a disclosed solver change".

**E3. Robustness (patience halved, p = 0.6, 10 fresh seeds).**
- Abandonment −6.7% to −14.3%.
- Profit between −0.34% and +0.14%.

**E4. Versus the rule-based allocator (fresh seeds 950–969 × 8 regimes, queue environment).**
- Final method profit **$124,309 vs $105,349** per 2.5-h episode (+18%).
- Abandoned requests 1,104 vs 1,378 (−20%).

**E5. Confidence weighting "A" (a modest refinement).** Validated on 20 fresh seeds × 8 regimes.
- **+$152 per episode (+0.12%, CI +$74 to +$231)** over QueueAware-MPC.
- Abandonment unchanged.
- Positive in all 8 regimes; false spike +$474.
- The originally planned two-branch scenario tree did **not** pass; only the blended version did.
- It gave no extra benefit in the 12-h test.

**E6. 12-hour stress test.** A synthetic day built by repeating the real 19:00–22:00 Brooklyn pattern 4× at demand levels 0.7/1.0/0.85/1.15, with a surge, a collapse, a false spike and a drift in one run. 10 fresh seeds.
- Versus CUSUM-SMPC: abandonment **−15.7%**, profit **+0.33%**.
- Versus the rule-based allocator: **+$93,032 per day**.
- 0 solver failures; p95 decision time 2.8 s.
- **Limitation (preregistered criterion failed):** in the last, heaviest 3-hour block, the profit advantage turned negative (−$824) while the abandonment advantage was largest (−780 riders).
- Conclusion to state: the service gains persist over a long run; the profit advantage weakens under sustained heavy demand.

**E7. Coordination spectrum (fresh seeds 950–969 × 8 regimes, relative to central QueueAware + A).**

| Mode | Profit (% of central) | Abandoned riders | Other |
|---|---|---|---|
| Event-triggered hierarchical (coordinator called on 60% of steps) | **99.2%** (−$976, CI −$1,113 to −$840) | **+1.2%** | +$17,983 over rule-based. Note: our pre-set target was ≤50% coordinator calls; it needed 60%. |
| Fully decentralised learned zone agents | **97.75%** | **+23.4%** | Graph network per zone, only local data + neighbour messages, trained by imitation + DAgger; 2 ms per decision; +$16,161 over rule-based. **Failed** our pre-set abandonment criterion. Biggest losses in city-wide surges, where global coordination matters. |
| Competitive zone auction (dev-seed screening only, earlier simulator variant without queues) | −14% to −22% profit vs central | n/a | A zone inflating its bids gained +3.8% of trips (manipulable). Rejected. |

**E8. Negative results** (one sentence at most in the abstract): service floors, adaptive horizons, decision-critical scenario selection, policy gating, debt-based fairness and zone auctions all failed against tuned baselines.

**E9. Reproducibility**
- All code, configs, hashed plans and raw results are archived.
- A heuristic that simply carries the backlog forward cut abandonment by only ~1% (vs ~17%), so the gain comes from planning the queue inside the optimisation.

---

## 7. Novelty: claim exactly this, with prior art credited

**Prior work and its gaps**

| Paper | What it does | What it does not do |
|---|---|---|
| Zhang, Rossi & Pavone (2016), MPC for AMoD | Plans for waiting customers | No abandonment; no shift detection; minimises waiting count, not profit; small instance |
| Iglesias et al. (2018), data-driven MPC | Point-forecast MPC | No abandonment; no shift detection; lists uncertainty-aware MPC as future work |
| Li, Dimakis & Courcoubetis (2025) | Models abandonment with repositioning | Steady-state game with constant demand; no look-ahead controller, no demand shifts, synthetic only |
| Tresca et al. (2025), RL4AMOD | The simulator we use | Centralised policy; lists multi-agent extension as future work |
| Kim et al. (2021) | Distributed ADMM for AMoD | (cite only if needed) |

**What is ours:**
1. Rider abandonment integrated into a stochastic look-ahead LP that runs with online, per-zone change detection.
2. Confidence weighting of detected shifts against false alarms (small but validated gain).
3. On the simulator's own benchmark, a measured coordination spectrum: central → event-triggered → fully decentralised → market. It quantifies what each level of agent autonomy costs. This answers Theme 4's "compete vs cooperate" with evidence.
4. An evaluation protocol unusual for this area: tuned strong baselines, preregistered fresh-seed tests, two cities, and failures reported.

**Wording:**
- Use "to our knowledge, prior AMoD controllers either… or…".
- **Never** say: first, novel algorithm, invented, revolutionary, guaranteed, optimal multi-agent, fully decentralised.
- Do not claim we compared against Zhang/Iglesias/Li implementations; we did not.

---

## 8. Team and plan

**Team:** two final-year Electronics & Communication Engineering students, NIT Warangal.
- **[Member 1 name — fill in]**: Python, AI/ML, simulation, optimisation integration, benchmarking, reproducible experiments.
- **Nirdesh Bhandari**: combinatorial allocation, mathematical and integer-linear optimisation, weighted fairness, algorithm analysis, evaluation design.
- Do not invent awards, publications or other affiliations.

**Status:** MVP and both stretch goals are implemented and tested; a demo exists.

**Plan:**
- **To 31 Oct:** freeze code; diagram; ask organisers about the multi-agent interpretation; submit.
- **10 Nov – 1 Dec (midway):**
  - reduce coordinator calls below 50% by running learned zone agents between calls;
  - fix the profit-under-sustained-load trade-off (tune the waiting penalty to the load);
  - estimate abandonment from data.
- **To 15 Dec:** live demo (Brooklyn + Shenzhen); a robustness dashboard.

**Risks (state briefly with mitigations):**
- Organisers' reading of "multi-agent" → portal question plus the measured coordination spectrum.
- Solver time at larger cities → interior point; origin-aggregated queues.
- Abandonment rate is assumed → sensitivity tests (E3).
- The 12-h day is synthetic → stated plainly.

---

## 9. Writing style

- Precise, concrete and calm. Readable by an interdisciplinary panel. Short sentences.
- Define each acronym once: MPC, CUSUM, LP.
- Prefer one strong number per claim over many numbers.
- Spend most words on the problem, architecture, method and evaluation, not on the history of failed ideas.
- No marketing words.

---

## 10. Design and layout (this is a document, keep it professional)

**Page 1–2: Abstract**
- A4 with ~2 cm margins; a serif or clean sans font at 10.5–11 pt.
- Bold section headings numbered 1–8.
- Title (≤ 14 words) and a one-line team/institution line.
- No images inside the abstract text. One small 3-row results table inside "Evaluation plan" is allowed only if the word count still fits; otherwise use prose.
- Must print cleanly in black and white.

**Page 3: Architecture diagram (separate page)**
- **Left column:** "Zone agents (×14)". One expanded card shows:
  - local observations (idle vehicles, waiting riders, requests vs profile, inbound vehicles);
  - CUSUM detector;
  - P(shift real);
  - local actions (serve own queue, follow last plan between coordinator calls).
- **Centre:** "Event trigger": a detector alarm in any zone, or every 5 steps.
- **Right:** "Look-ahead coordinator: QueueAware stochastic MPC". Inputs: confidence-weighted demand levels, queues, vehicles in transit. Horizon 60 min, 5 scenarios, backlog + abandonment dynamics. Output: repositioning flows.
- **Bottom:** "City simulator (RL4AMOD, Brooklyn/Shenzhen)", with a feedback arrow up to the zone agents: observed demand, service, waits, cancellations.
- **Visual distinction:** solid arrows for every-step local actions; dashed arrows for event-triggered coordination.
- **Corner inset:** the coordination spectrum bar showing central 100% / event-triggered 99.2% / decentralised 97.75% of profit, plus auction rejected.
- Neutral palette with one accent colour; readable in greyscale; labels ≥ 9 pt.
- **Consistency:** the diagram must not place the full optimiser inside each zone.

---

## 11. Self-review before finalising (revise once)

**Compliance**
- Exact Theme 4 / Problem 7.
- 8 headings in order; 600–900 words.
- Both MVP bullets explicitly mapped to E4 and E1.
- Both stretch goals addressed (shock + drift regime; E6, with its limitation).
- Simulator named; 2-person feasibility shown.
- The diagram is outside the word count.

**Accuracy**
- Every number traces to Section 6.
- Shenzhen is described with the solver change.
- A is called modest.
- The 12-h test is called synthetic and not uniformly successful.
- Decentralised agents are not presented as the controller.
- The hierarchy is not called fully decentralised.
- Simulation is not called real-world deployment.
- No invented comparisons against published implementations.

**Persuasion**
- The opening states the allocation problem under shifting demand within 2 sentences.
- The agents' roles are unambiguous.
- Novelty is specific and credited.
- Risks are stated without undermining the proposal.

---

## 12. Output (in this order)

**A. On the design canvas** (these pages only):
1. The final abstract, 1–1.5 pages.
2. The architecture diagram, 1 page.

**B. In your chat reply** (not on the canvas):
1. Exact word count of the abstract, headings included.
2. Rubric review as a skeptical judge: a 1–5 score per criterion, strongest evidence, main weakness, one fix, and the weighted total with arithmetic shown. Do not inflate.
3. Evidence audit: each number in the abstract → its E-item in Section 6.
4. A 2–3 sentence question for the Techfest portal's Doubt section, asking whether "cooperative zone agents that observe and act locally, with an event-triggered look-ahead coordinator" satisfies Problem 7's multi-agent requirement.
5. Submission checklist: theme/problem, 8 sections, word count, originality wording, diagram consistency, team leader submits once, before 31 Oct.
