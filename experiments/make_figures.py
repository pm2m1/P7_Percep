"""Figures A-J for the tournament. Each figure is skipped (with a note) if its input data does not exist yet."""
import os, sys, json, glob, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
ST = os.path.join(ROOT, "statistics"); FG = os.path.join(ROOT, "figures"); os.makedirs(FG, exist_ok=True)
plt.rcParams.update({"font.size": 9, "figure.dpi": 140})
IDEA = lambda p: {"i1": "1 ServiceShield", "i2": "2 HorizonValue", "i3": "3 DecisionCritical", "i4": "4 RiskGate", "i5": "5 FairDebt", "i6": "6 Auction"}.get(p[:2], "baseline")
COL = {"1 ServiceShield": "C0", "2 HorizonValue": "C1", "3 DecisionCritical": "C2", "4 RiskGate": "C3", "5 FairDebt": "C4", "6 Auction": "C5", "baseline": "k"}
made = []


def save(fig, name): fig.tight_layout(); fig.savefig(os.path.join(FG, name)); plt.close(fig); made.append(name)


def fig_A():
    f = os.path.join(ROOT, "decisions", "feasibility_matrix.csv")
    if not os.path.exists(f): return
    d = pd.read_csv(f); cols = [c for c in d.columns if c not in ("idea", "notes")]
    M = d[cols].replace({"PASS": 2, "PARTIAL": 1, "FAIL": 0, "N/A": np.nan}).astype(float).values
    fig, ax = plt.subplots(figsize=(1.1 * len(cols) + 2.5, 0.45 * len(d) + 1.2))
    ax.imshow(M, cmap="RdYlGn", vmin=0, vmax=2, aspect="auto")
    for i in range(len(d)):
        for j, c in enumerate(cols): ax.text(j, i, d.iloc[i][c], ha="center", va="center", fontsize=7)
    ax.set_xticks(range(len(cols)), cols, rotation=30, ha="right"); ax.set_yticks(range(len(d)), d.idea)
    ax.set_title("A. Stage-0/1 feasibility matrix"); save(fig, "A_feasibility_matrix.png")


def fig_B():
    f = os.path.join(ST, "stage1_main_paired.csv")
    if not os.path.exists(f): return
    d = pd.read_csv(f); d = d[(d.ref == "cusum_smpc") & (d.metric == "profit")].copy()
    d = d[d.candidate.str.match(r"i\d_|cusum_sw|oracle|reactive|smpc|mpc_point")]
    d["idea"] = d.candidate.map(IDEA); d = d.sort_values("diff")
    fig, ax = plt.subplots(figsize=(7, 0.22 * len(d) + 1))
    y = np.arange(len(d)); ax.errorbar(d["diff"], y, xerr=[d["diff"] - d.lo, d.hi - d["diff"]], fmt="none", ecolor="0.6")
    ax.scatter(d["diff"], y, c=[COL[i] for i in d.idea], s=14, zorder=3); ax.axvline(0, color="k", lw=.7)
    ax.set_yticks(y, d.candidate, fontsize=7); ax.set_xscale("symlog", linthresh=1000)
    ax.set_xlabel("Δ profit per episode vs tuned CUSUM-SMPC ($, 95% paired CI, dev seeds 20-24 x 8 scenarios)")
    ax.set_title("B. Stage-1 screening leaderboard"); save(fig, "B_screening_leaderboard.png")


def fig_C():
    f = os.path.join(ST, "stage2_service_fairness_frontier.csv")
    if not os.path.exists(f): return
    a = pd.read_csv(f, index_col=0)
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
    for ax, col, lab in zip(axs, ["service_A", "worst_zone", "max_depriv"], ["affected-zone service", "worst-zone service", "max deprivation (lower=better)"]):
        for fam, mk, c in [("baseline", "o-", "k"), ("candidate", "s", None), ("static_floor", "^", "C7")]:
            s = a[a.family == fam].sort_values("profit")
            if fam == "candidate":
                for pre, cc in [("lexi", "C0"), ("hard", "C9"), ("fairdebt", "C4")]:
                    q = s[s.index.str.startswith(pre)]; ax.scatter(q.profit, q[col], marker="s", c=cc, label=pre, zorder=3)
            else:
                ax.plot(s.profit, s[col], mk, c=c, ms=4, label="service-weight sweep" if fam == "baseline" else "static fairness floor")
        ax.set_xlabel("mean profit / episode ($)"); ax.set_ylabel(lab)
    axs[0].legend(fontsize=7); fig.suptitle("C. Pareto frontiers on validation seeds 30-39 (8 scenarios)"); save(fig, "C_pareto_frontier.png")


def fig_D():
    f = os.path.join(ROOT, "raw_results", "latency", "pipeline_latency_summary.csv")
    g = os.path.join(ST, "stage1_main_agg.csv")
    if not (os.path.exists(f) and os.path.exists(g)): return
    L = pd.read_csv(f, index_col=0); A = pd.read_csv(g, index_col=0)
    mp = {"cusum_smpc_H20_S5": "cusum_smpc", "H10_S5": "i2_H10", "H15_S5": "i2_H15", "H30_S5": "i2_H30", "travel_rule": "i2_travel",
          "H10_dualterm(ref30/5)": "i2_H10_dualterm", "H15_dualterm(ref30/5)": "i2_H15_dualterm", "S3_random": "i3_random_S3",
          "S10_random": "i3_random_S10", "S5_lhs": "i3_lhs_S5", "S5_kmeans(25)": "i3_kmeans_S5", "S5_critical(25)": "i3_critical_S5", "S3_critical(25)": "i3_critical_S3"}
    fig, ax = plt.subplots(figsize=(6.5, 4.2)); base = A.loc["cusum_smpc", "profit"]
    for k, p in mp.items():
        if k in L.index and p in A.index:
            ax.scatter(L.loc[k, "p95_ms"], 100 * A.loc[p, "profit"] / base, c=COL[IDEA(p)], s=20); ax.annotate(k, (L.loc[k, "p95_ms"], 100 * A.loc[p, "profit"] / base), fontsize=6)
    ax.axhline(99, ls=":", c="r"); ax.set_xlabel("isolated serial p95 decision latency (ms)"); ax.set_ylabel("profit (% of CUSUM-SMPC, dev seeds)")
    ax.set_title("D. Runtime vs quality"); save(fig, "D_runtime_vs_quality.png")


def fig_E():
    f = os.path.join(ST, "stage2_service_fairness_frontier.csv"); g = os.path.join(ST, "stage1_main_agg.csv")
    src = f if os.path.exists(f) else g
    if not os.path.exists(src): return
    a = pd.read_csv(src, index_col=0); a = a[[not p.startswith(("i6", "reactive", "ed", "i4")) for p in a.index]]
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    for p in a.index:
        c = "C4" if "fair" in p else ("k" if p.startswith(("sw", "cusum")) else "C0")
        for k, col in enumerate(["worst_zone", "jain" if "jain" in a else "max_depriv"]):
            ax[k].scatter(a.loc[p, "profit"], a.loc[p, col], c=c, s=14); ax[k].annotate(p, (a.loc[p, "profit"], a.loc[p, col]), fontsize=5)
    ax[0].set_ylabel("worst-zone service"); ax[1].set_ylabel("Jain index" if "jain" in a else "max deprivation")
    for x in ax: x.set_xlabel("profit / episode ($)")
    fig.suptitle(f"E. Fairness vs profit ({'validation' if src == f else 'dev'} seeds)"); save(fig, "E_fairness_vs_profit.png")


def fig_F():
    g = os.path.join(ST, "stage1_main_agg.csv"); h = os.path.join(ST, "stage1_idea6_misreport.csv")
    if not os.path.exists(g): return
    a = pd.read_csv(g, index_col=0); fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    q = a[a.index.str.startswith("i6")]
    ax[0].scatter(q.msgs, q.profit, c="C5"); [ax[0].annotate(p, (q.loc[p, "msgs"], q.loc[p, "profit"]), fontsize=6) for p in q.index]
    ax[0].axhline(a.loc["cusum_smpc", "profit"], c="k", ls="--", label="centralised CUSUM-SMPC (0 msgs)"); ax[0].axhline(a.loc["reactive", "profit"], c="C7", ls=":", label="reactive")
    ax[0].set_xscale("log"); ax[0].set_xlabel("messages / episode"); ax[0].set_ylabel("profit / episode ($)"); ax[0].legend(fontsize=7)
    if os.path.exists(h):
        m = pd.read_csv(h); ax[1].bar(m.mech, 100 * m.rel_gain_mean, yerr=[100 * (m.rel_gain_mean - m.rel_gain_lo), 100 * (m.rel_gain_hi - m.rel_gain_mean)], color="C5")
        ax[1].axhline(1, c="r", ls=":", label="+1% manipulation threshold"); ax[1].set_ylabel("misreporting zone 6: served trips gain (%)"); ax[1].legend(fontsize=7)
    fig.suptitle("F. Communication vs performance, and a manipulation test (x1.5 inflated bids)"); save(fig, "F_communication_vs_performance.png")


def fig_G():
    f = os.path.join(ST, "stage1_queue_episodes.csv")
    if not os.path.exists(f): return
    e = pd.read_csv(f); fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    pols = sorted(e.policy.unique())
    ax[0].boxplot([e[e.policy == p].wait_mean_min for p in pols], labels=pols); ax[0].set_ylabel("mean wait (min)")
    ax[1].boxplot([e[e.policy == p].q_abandoned for p in pols], labels=pols); ax[1].set_ylabel("abandoned requests / episode")
    for x in ax: x.tick_params(axis="x", rotation=30, labelsize=7)
    fig.suptitle("G. Wait-time / abandonment distribution, queue env p=0.3 (episodes)"); save(fig, "G_wait_time_distribution.png")


def fig_H():
    f = os.path.join(ST, "confirm_by_scenario.csv")
    if not os.path.exists(f): return
    d = pd.read_csv(f); P = d.pivot_table(index="contrast", columns="scenario", values="mean_diff")
    fig, ax = plt.subplots(figsize=(1.0 * P.shape[1] + 3, 0.5 * P.shape[0] + 1.5)); v = np.nanmax(np.abs(P.values))
    Pn = P.values / np.nanmax(np.abs(P.values), axis=1, keepdims=True)
    sgn = np.array([-1.0 if "abandon" in c else 1.0 for c in P.index])[:, None]      # blue = good for both metrics
    ax.imshow(sgn * Pn, cmap="RdBu", vmin=-1, vmax=1, aspect="auto")
    for i in range(P.shape[0]):
        for j in range(P.shape[1]): ax.text(j, i, f"{P.values[i, j]:.0f}", ha="center", va="center", fontsize=7)
    ax.set_xticks(range(P.shape[1]), P.columns, rotation=30, ha="right"); ax.set_yticks(range(P.shape[0]), P.index, fontsize=7)
    ax.set_title("H. Robustness matrix: Δ vs CUSUM-SMPC by scenario (fresh seeds; colour row-scaled, blue = better)"); save(fig, "H_robustness_matrix.png")


def fig_I():
    f = os.path.join(ST, "confirm_primary.csv")
    if not os.path.exists(f): return
    d = pd.read_csv(f); fig, ax = plt.subplots(figsize=(7, 0.5 * len(d) + 1.2)); y = np.arange(len(d))
    ax.errorbar(d.mean_diff, y, xerr=[d.mean_diff - d.lo, d.hi - d.mean_diff], fmt="o", capsize=3); ax.axvline(0, c="k", lw=.7)
    if "threshold" in d: ax.scatter(d.threshold, y, marker="|", c="r", s=200, label="frozen PASS threshold"); ax.legend(fontsize=7)
    ax.set_yticks(y, d.label, fontsize=7); ax.set_title("I. Confirmatory statistics (P1/P2: 97.5% Bonferroni CIs; S4: 95%)"); save(fig, "I_statistics.png")


def fig_J():
    f = os.path.join(ST, "stage1_main_paired.csv")
    if not os.path.exists(f): return
    d = pd.read_csv(f); d = d[d.ref == "cusum_smpc"].pivot_table(index="candidate", columns="metric", values="diff")
    groups = {"terminal value (H10)": ["i2_H10", "i2_H10_dualterm"], "terminal value (H15)": ["i2_H15", "i2_H15_dualterm"],
              "floor type": ["i1_hard_rho1", "i1_soft_lam10", "i1_lexi_eps0", "i1_lexi_eps02"], "fair: debt vs static": ["i5_fairfloor_l20", "i5_fairdebt_l100", "i5_fairdebt_l300"],
              "scenario selection (S5)": ["i3_lhs_S5", "i3_kmeans_S5", "i3_critical_S5"], "gate mode": ["i4_gate_lcb", "i4_gate_ferr", "i4_gate_alarm"]}
    fig, axs = plt.subplots(2, 3, figsize=(12, 6))
    for ax, (g, ps) in zip(axs.flat, groups.items()):
        ps = [p for p in ps if p in d.index]; ax.bar(ps, d.loc[ps, "profit"], color="C0"); ax.set_title(g, fontsize=8); ax.tick_params(axis="x", rotation=25, labelsize=6)
        ax2 = ax.twinx(); ax2.plot(ps, 100 * d.loc[ps, "worst_zone_service"], "rs-", ms=4); ax2.set_ylabel("Δ worst-zone (pp)", color="r", fontsize=7)
        ax.set_ylabel("Δ profit ($)", fontsize=7); ax.axhline(0, c="k", lw=.5)
    fig.suptitle("J. Ablations (dev seeds; Δ vs CUSUM-SMPC)"); save(fig, "J_ablations.png")


if __name__ == "__main__":
    for f in [fig_A, fig_B, fig_C, fig_D, fig_E, fig_F, fig_G, fig_H, fig_I, fig_J]:
        try: f()
        except Exception as ex: print("FAILED", f.__name__, repr(ex))
    print("made:", made)
