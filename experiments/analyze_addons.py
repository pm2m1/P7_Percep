"""Analysis for add-on screening/validation exactly per decisions/addons_screening_plan.md.
usage: python experiments/analyze_addons.py screen|validate"""
import os, sys, glob, json, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import episodes
from scipy import stats
stage = sys.argv[1] if len(sys.argv) > 1 else "screen"; D = os.path.join(ROOT, "raw_results/addons", stage)
OUT = os.path.join(ROOT, "statistics"); res = {}; tables = []


def load(env):
    fs = sorted(f for f in glob.glob(f"{D}/{env}_*.csv") if not f.endswith("_meta.csv"))
    if not fs: return None
    r = pd.concat([pd.read_csv(f) for f in fs]); m = pd.concat([pd.read_csv(f.replace(".csv", "_meta.csv")) for f in fs])
    keep = ["scenario", "policy", "seed", "q_abandoned", "q_balked", "wait_mean_min", "solver_failures", "syncs", "lbl_p_mean", "p_hat_final", "q_conservation_err", "p95_latency_ms"]
    e = episodes(r).merge(m[[c for c in keep if c in m]], on=["scenario", "policy", "seed"])
    e["lost"] = e.q_abandoned + e.q_balked.fillna(0); return e


def ci(d, level=0.95):
    n = len(d); m = d.mean(); se = d.std(ddof=1) / np.sqrt(n); q = stats.t.ppf(1 - (1 - level) / 2, n - 1)
    return dict(mean=m, lo=m - q * se, hi=m + q * se, p=float(2 * stats.t.sf(abs(m / se), n - 1)) if se > 0 else 0.0, n=n)


def contrast(e, c, ref="q2", mets=("profit", "q_abandoned", "lost", "wait_mean_min")):
    out = {}
    for met in mets:
        P = e.pivot_table(index=["seed", "scenario"], columns="policy", values=met)
        d = (P[c] - P[ref]).groupby("seed").mean(); b = P[ref].groupby("seed").mean().mean()
        out[met] = {**ci(d), "rel": ci(d)["mean"] / b if b else np.nan, "ref": b}
    P = e.pivot_table(index=["scenario", "seed"], columns="policy", values="profit")
    out["profit_by_scenario"] = (P[c] - P[ref]).groupby("scenario").mean().round(1).to_dict()
    x = e[e.policy == c]; out["solver_failures"] = int(x.solver_failures.sum())
    if x.syncs.notna().any(): out["sync_frac"] = float(x.syncs.mean() / 50)
    return out


for env, cands in [("p03", ["A_lbl_p50", "A_lbl_p30", "A_lblmean_p50", "C_ma_K3", "C_ma_K5", "C_ma_K10", "C_ma_K5_noevent"]),
                   ("balk30", ["B_cens_k30", "B_cens_k15"]), ("p06", ["D_pat"]), ("p015", ["D_pat"])]:
    e = load(env)
    if e is None: continue
    for c in cands:
        if c not in set(e.policy): continue
        x = contrast(e, c); k = f"{env}:{c}"; P, A = x["profit"], x["q_abandoned"]
        if c.startswith("A_"): x["PASS"] = bool(P["rel"] >= 0.001 and P["lo"] > 0 and A["rel"] <= 0.02)
        if c.startswith("B_"): x["PASS"] = bool(P["rel"] >= 0.001 and P["lo"] > 0 and x["lost"]["mean"] < 0)
        if c.startswith("C_"): x["PASS"] = bool(P["lo"] / P["ref"] >= -0.01 and A["rel"] <= 0.02 and x.get("sync_frac", 1) <= 0.5)
        res[k] = x
        tables.append(dict(env=env, addon=c, d_profit=P["mean"], lo=P["lo"], hi=P["hi"], rel_pct=100 * P["rel"], d_aband_pct=100 * A["rel"],
                           d_lost=x["lost"]["mean"], sync_frac=x.get("sync_frac"), fails=x["solver_failures"], PASS=x.get("PASS")))
if "p06:D_pat" in res and "p015:D_pat" in res:
    a, b = res["p06:D_pat"]["profit"], res["p015:D_pat"]["profit"]
    ok = lambda u, v: u["lo"] > 0 and v["rel"] >= -0.001
    passD = ok(a, b) or ok(b, a)
    for k in ["p06:D_pat", "p015:D_pat"]: res[k]["PASS_D"] = bool(passD)
json.dump(res, open(os.path.join(OUT, f"addons_{stage}.json"), "w"), indent=1, default=float)
t = pd.DataFrame(tables); t.to_csv(os.path.join(OUT, f"addons_{stage}_table.csv"), index=False)
pd.set_option("display.width", 220); print(t.round(3).to_string())
for k, v in res.items(): print(k, "by scenario:", v["profit_by_scenario"])
