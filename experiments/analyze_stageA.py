"""Stage A (retrospective): rule baselines run in v2 on seeds 200-219, paired with the stored v1 fresh-confirmation run."""
import sys, os, pandas as pd, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import episodes, paired, recovery
V1 = sys.argv[1]
r = pd.concat([pd.read_csv(os.path.join(ROOT, "results/baseline_comparison/stageA_rules_seeds200_219.csv")),
               pd.read_csv(os.path.join(V1, "results/raw/confirm_fresh.csv")).assign(voluntary_rejections=np.nan)])
r["policy"] = r.policy.replace({"abl_no_horizon": "bocpd_smpc_v1"})
e = episodes(r).merge(recovery(r), on=["scenario", "policy", "seed"], how="left")
tab = e.groupby(["scenario", "policy"]).agg(profit=("profit", "mean"), service=("service", "mean"), service_A=("service_A", "mean"),
      service_A_post=("service_A_post", "mean"), rejections=("rejections", "mean"), reb_cost=("reb_cost", "mean"),
      empty_veh_steps=("empty_veh_steps", "mean"), recovery_med=("recovery_steps", "median"), lat_p95=("lat_p95_ms", "max")).round(3)
tab.to_csv(os.path.join(ROOT, "results/baseline_comparison/stageA_table.csv"))
st = pd.concat([paired(e, "bocpd_smpc_v1", ref, m) for ref in ["reactive", "ed", "mpc_point"] for m in ["profit", "service", "service_A", "service_A_post"]])
st.to_csv(os.path.join(ROOT, "results/baseline_comparison/stageA_paired.csv"), index=False)
pd.set_option("display.width", 250)
print(tab.reset_index().pivot(index="scenario", columns="policy", values="profit").round(0).to_string())
print(tab.reset_index().pivot(index="scenario", columns="policy", values="service_A_post").round(3).to_string())
x = st[st.ref == "reactive"].copy(); x["txt"] = x.mean_diff.round(3).astype(str) + " [" + x.t_lo.round(3).astype(str) + "," + x.t_hi.round(3).astype(str) + "]"
print(x.pivot(index="scenario", columns="metric", values="txt").to_string())
