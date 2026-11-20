"""Tuned-baseline leaderboard: dev grid (seeds 0-4) + validation (seeds 10-19), with budgets and paired CIs vs the frozen BOCPD-SMPC."""
import sys, os, json, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import episodes, paired
dev = episodes(os.path.join(ROOT, "results/tuned_baselines/tuning_dev_seeds0_4.csv")); val = episodes(os.path.join(ROOT, "results/tuned_baselines/validation_seeds10_19.csv"))
dm = pd.read_csv(os.path.join(ROOT, "results/tuned_baselines/tuning_dev_seeds0_4_meta.csv"))
dev["method"] = dev.policy.str.split("|").str[0]; val["method"] = val.policy.str.split("|").str[0]
frozen = json.load(open(os.path.join(ROOT, "configs/policies_frozen.json")))
rows = []
P = "bocpd_smpc|H20_hz30_a4.0"
for meth, g in dev.groupby("method"):
    v = val[val.method == meth]; best = v.groupby("policy").profit.mean().idxmax() if len(v) else None
    pr = paired(val, best, P, "profit", by_scenario=False).iloc[0] if best and best != P else None
    rows.append(dict(method=meth, configs_dev=g.policy.nunique(), dev_episodes=len(g), val_configs=v.policy.nunique(), val_episodes=len(v),
                     mean_ms_per_step=float(g.latency_ms.mean()), dev_best=g.groupby("policy").profit.mean().idxmax(),
                     dev_best_profit=g.groupby("policy").profit.mean().max(), frozen=best, val_profit=v[v.policy == best].profit.mean() if best else np.nan,
                     val_service=v[v.policy == best].service.mean() if best else np.nan, val_service_A=v[v.policy == best].service_A.mean() if best else np.nan,
                     diff_vs_bocpd=pr.mean_diff if pr is not None else 0.0, ci_lo=pr.t_lo if pr is not None else 0.0, ci_hi=pr.t_hi if pr is not None else 0.0))
L = pd.DataFrame(rows).sort_values("val_profit", ascending=False)
L.to_csv(os.path.join(ROOT, "results/tuned_baselines/tuned_leaderboard.csv"), index=False)
pd.set_option("display.width", 250); print(L.round(1).to_string(index=False))
