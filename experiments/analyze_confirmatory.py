"""Confirmatory analysis exactly as preregistered in docs/PREREGISTRATION.md (written before seeds 300-349 were run).
usage: python experiments/analyze_confirmatory.py results/confirmatory/conf_seeds300_349.csv"""
import sys, os, json, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import episodes, paired, holm, recovery
f = sys.argv[1]; out = os.path.dirname(os.path.abspath(f))
pre = json.load(open(os.path.join(ROOT, "configs/preregistration.json")))
P, RIV = pre["proposed"], pre["primary_rival"]
r = pd.read_csv(f); e = episodes(r).merge(recovery(r, ref=pre.get("recovery_ref", "oracle_pf")), on=["scenario", "policy", "seed"], how="left")
e.to_csv(f.replace(".csv", "_episodes.csv"), index=False)
res = {}
# ---- primary: per-seed mean over the 8 scenarios, paired over seeds
prim = paired(e, P, RIV, "profit", by_scenario=False).iloc[0].to_dict()
svc = paired(e, P, RIV, "service_A", by_scenario=False).iloc[0].to_dict()
base = e[e.policy == RIV].groupby("seed").profit.mean().mean()
res["primary"] = dict(contrast=f"{P} - {RIV}", mean_diff=prim["mean_diff"], ci=[prim["t_lo"], prim["t_hi"]], rel_pct=100 * prim["mean_diff"] / base,
                      p=prim["p_two_sided"], dz=prim["dz"], win_rate_seeds=prim["win_rate"],
                      S1_ci_excludes_zero=bool(prim["t_lo"] > 0), S2_practical=bool(prim["mean_diff"] >= pre["practical_threshold_usd"]),
                      service_A_diff_pp=100 * svc["mean_diff"], service_A_ci_pp=[100 * svc["t_lo"], 100 * svc["t_hi"]],
                      S3_service_noninferior=bool(100 * svc["t_lo"] > -pre["service_margin_pp"]))
res["primary"]["SUCCESS"] = res["primary"]["S1_ci_excludes_zero"] and res["primary"]["S2_practical"] and res["primary"]["S3_service_noninferior"]
# ---- secondary: per scenario, Holm within each family
fams = []
for ref in pre["secondary_refs"]:
    for m in ("profit", "service_A", "service"):
        d = paired(e, P, ref, m); d["family"] = f"{P} vs {ref} [{m}]"; fams.append(holm(d))
sec = pd.concat(fams); sec.to_csv(os.path.join(out, "secondary_paired_holm.csv"), index=False)
if pre.get("service_weighted"):
    sw = pre["service_weighted"]
    fams2 = [holm(paired(e, sw, ref, m)).assign(family=f"{sw} vs {ref} [{m}]") for ref in ("reactive", RIV, P) for m in ("profit", "service_A")]
    pd.concat(fams2).to_csv(os.path.join(out, "service_weighted_paired_holm.csv"), index=False)
    res["service_weighted_pooled"] = {ref: {m: paired(e, sw, ref, m, by_scenario=False).iloc[0][["mean_diff", "t_lo", "t_hi"]].to_dict() for m in ("profit", "service_A", "service")} for ref in ("reactive", RIV, P)}
tab = e.groupby(["scenario", "policy"]).agg(profit=("profit", "mean"), service=("service", "mean"), service_A=("service_A", "mean"),
      rejections=("rejections", "mean"), reb_cost=("reb_cost", "mean"), empty_veh_steps=("empty_veh_steps", "mean"),
      recovery_median=("recovery_steps", "median"), recovery_censored=("recovery_steps", lambda s: s.isna().mean()),
      lat_mean_ms=("latency_ms", "mean"), lat_p95_ms=("lat_p95_ms", "max")).round(4)
tab.to_csv(os.path.join(out, "table_by_scenario_policy.csv"))
lead = e.groupby("policy").agg(profit=("profit", "mean"), service=("service", "mean"), service_A=("service_A", "mean"), lat_p95_ms=("lat_p95_ms", "max")).sort_values("profit", ascending=False)
lead.to_csv(os.path.join(out, "leaderboard_pooled.csv"))
meta = pd.read_csv(f.replace(".csv", "_meta.csv"))
res["integrity"] = dict(episodes=len(meta), max_conserv_err=float(meta.max_conserv_err.max()), max_service_excess=float(meta.max_service_excess.max()), solver_failures=int(meta.solver_failures.sum()))
worst = sec[(sec.metric == "profit")].sort_values("mean_diff").head(5)[["family", "scenario", "mean_diff", "t_lo", "t_hi", "p_holm"]]
res["worst_regressions"] = worst.to_dict("records")
json.dump(res, open(os.path.join(out, "confirmatory_result.json"), "w"), indent=1, default=float)
pd.set_option("display.width", 250); print(json.dumps(res, indent=1, default=float)); print(lead.round(3).to_string())
x = sec[sec.metric == "profit"].copy(); x["cell"] = x.mean_diff.round(0).astype(int).astype(str) + np.where(x.p_holm < .05, "*", "")
print(x.pivot(index="scenario", columns="family", values="cell").to_string())
