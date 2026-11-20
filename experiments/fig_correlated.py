"""Diagnostic figure for the correlated multi-zone failure (dev seeds 0-4, results/correlated_shift/diag1*)."""
import os, sys, json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import episodes
C = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]; INK2 = "#52514e"; GRID = "#e4e3df"
plt.rcParams.update({"font.size": 8.5, "axes.grid": True, "grid.color": GRID, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb", "savefig.facecolor": "#fcfcfb", "axes.edgecolor": GRID})
d = pd.read_csv(os.path.join(ROOT, "results/correlated_shift/diag1_diag.csv.gz")); r = pd.read_csv(os.path.join(ROOT, "results/correlated_shift/diag1.csv"))
meta = pd.read_csv(os.path.join(ROOT, "results/correlated_shift/diag1_meta.csv")); Z = json.loads(meta.zones.iloc[0])["corr"]
d = d[d.scenario == "correlated"]; r = r[r.scenario == "correlated"]
pols = [("mpc_point", "point MPC, H=10"), ("oracle_pf", "perfect foresight, H=10"), ("oracle_H20", "perfect foresight, H=20"), ("bocpd_smpc", "BOCPD-SMPC, H=10")]
fig, ax = plt.subplots(2, 3, figsize=(12, 6.4))
g = d[(d.policy == "bocpd_smpc") & d.zone.isin(Z)].groupby("t")
ax[0, 0].plot(g.true_rate.sum(), color=INK2, lw=2, label="true rate (4 zones)")
ax[0, 0].plot(g.expected_profile.sum(), color=C[0], lw=2, ls="--", label="historical profile = point-MPC forecast")
gg = d[(d.policy == "bocpd_smpc") & d.zone.isin(Z)].assign(pred=lambda x: x.expected_profile * x.theta).groupby("t").pred.sum()
ax[0, 0].plot(gg, color=C[2], lw=2, label="BOCPD posterior-mean forecast")
ax[0, 0].set_title("forecast vs truth, 4 zones (sum)"); ax[0, 0].legend(fontsize=7, frameon=False)
for k, (p, lab) in enumerate(pols):
    x = r[r.policy == p].groupby("t"); ax[0, 1].plot(x.voluntary_rejections.mean(), color=C[k], lw=2, label=lab)
    y = d[(d.policy == p) & d.zone.isin(Z)].groupby("t"); ax[0, 2].plot(y.idle_after_match.sum() / 5, color=C[k], lw=2, label=lab)
    ax[1, 0].plot(x.served_A.mean() / x.req_A.mean(), color=C[k], lw=2, label=lab)
    ax[1, 1].plot(y.reb_in.sum() / 5, color=C[k], lw=2, label=lab)
ax[0, 1].set_title("refused requests with idle car in zone"); ax[0, 2].set_title("idle cars after matching (4 zones)")
ax[1, 0].set_title("service ratio in correlated zones"); ax[1, 1].set_title("rebalancing arrivals scheduled into correlated zones")
ax[0, 1].legend(fontsize=7, frameon=False)
for a in ax.flat[:5]: a.axvline(15, color=INK2, lw=1, ls="--"); a.set_xlabel("step (3 min)")
e = episodes(r); comp = e.groupby("policy")[["revenue", "pax_cost", "reb_cost", "profit"]].mean().loc[[p for p, _ in pols]] / 1000
xs = np.arange(4); w = 0.2
for k, col in enumerate(["revenue", "pax_cost", "reb_cost", "profit"]):
    ax[1, 2].bar(xs + (k - 1.5) * w, comp[col], w * 0.92, color=C[k], label=col)
ax[1, 2].set_xticks(xs); ax[1, 2].set_xticklabels(["point H10", "PF H10", "PF H20", "BOCPD H10"]); ax[1, 2].set_title("profit components ($k / episode)"); ax[1, 2].legend(fontsize=7, frameon=False)
fig.suptitle("Correlated ×1.8 rise in zones " + str(Z) + ": the failure follows the horizon, not the forecast", fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, "figures/correlated_diagnosis.png"), dpi=150)
