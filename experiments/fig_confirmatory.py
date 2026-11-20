"""Figures for the confirmatory run (seeds 300-349)."""
import os, sys, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import paired
C = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]; INK = "#0b0b0b"; INK2 = "#52514e"; GRID = "#e4e3df"
plt.rcParams.update({"font.size": 8.5, "axes.grid": True, "grid.color": GRID, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb", "savefig.facecolor": "#fcfcfb", "axes.edgecolor": GRID})
e = pd.read_csv(os.path.join(ROOT, "results/confirmatory/conf_seeds300_349_episodes.csv"))
scen = ["stationary", "surge", "collapse", "drift", "shock_drift", "false_spike", "wrong_forecast", "correlated"]
# 1. forest: BOCPD-SMPC minus each comparator, per scenario
refs = [("cusum_smpc", "tuned CUSUM-SMPC (primary rival)"), ("ewma_smpc", "tuned EWMA-SMPC"), ("smpc", "tuned SMPC (no estimator)"), ("mpc_point", "point MPC (H=20)")]
fig, axs = plt.subplots(1, 4, figsize=(13, 3.6), sharey=True)
for a, (rf, lab) in zip(axs, refs):
    d = paired(e, "bocpd_smpc", rf, "profit").set_index("scenario").loc[scen]; y = np.arange(len(scen))[::-1]
    a.axvline(0, color=INK2, lw=1); a.hlines(y, d.t_lo, d.t_hi, color=C[0], lw=2); a.plot(d.mean_diff, y, "o", color=C[0], ms=4.5)
    a.set_yticks(y); a.set_yticklabels(scen); a.set_title("BOCPD-SMPC − " + lab, fontsize=8.5, color=INK); a.set_xlabel("Δ profit, $/episode (95% CI)")
fig.suptitle("Confirmatory test, 50 untouched seeds (300–349): primary contrast fails — tuned CUSUM-SMPC is as good or better", fontsize=10, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures/confirmatory_forest.png"), dpi=150); plt.close(fig)
# 2. profit vs affected-zone service (pooled per policy, mean over scenarios), seed-level error bars
pol = [("ed", "ED (rule)"), ("reactive", "Reactive (rule)"), ("mpc_point", "point MPC"), ("smpc", "SMPC"), ("cusum_smpc", "CUSUM-SMPC"),
       ("bocpd_smpc", "BOCPD-SMPC"), ("bocpd_smpc_sw30", "BOCPD-SMPC, service-weighted"), ("oracle_pf", "perfect foresight (ref.)")]
fig, a = plt.subplots(figsize=(7.2, 4.6))
g = e.groupby(["policy", "seed"])[["profit", "service_A"]].mean().reset_index()
for k, (p, lab) in enumerate(pol):
    x = g[g.policy == p]; mx, my = x.service_A.mean() * 100, x.profit.mean() / 1000
    a.errorbar(mx, my, xerr=1.96 * x.service_A.std() * 100 / np.sqrt(len(x)), yerr=1.96 * x.profit.std() / 1000 / np.sqrt(len(x)), fmt="o", color=C[k % 8], ms=7, capsize=2)
    a.annotate(lab, (mx, my), textcoords="offset points", xytext={"cusum_smpc": (8, 8), "bocpd_smpc": (8, -12)}.get(p, (6, 4)), fontsize=7.5, color=INK2)
a.set_xlabel("service ratio in affected zones, % (mean over 8 scenarios)"); a.set_ylabel("episode profit, $k (mean over 8 scenarios)")
a.set_title("Profit vs affected-zone service, 50 confirmatory seeds", fontsize=10, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures/confirmatory_profit_vs_service.png"), dpi=150); plt.close(fig)
print("ok")
