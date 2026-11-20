"""Stage-2 analysis on validation seeds 30-39: frontier comparison (idea 1) and matched-compute comparison (idea 2).
Selection rules are those of decisions/stage2_plan.md (hashed before results)."""
import os, sys, json, glob, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.analyze_stage1 import load, zone_metrics
from experiments.stats_v2 import episodes, paired
OUT = os.path.join(ROOT, "statistics")


def per_policy(r, m):
    e = episodes(r).merge(zone_metrics(m), on=["scenario", "policy", "seed"])
    a = e.groupby("policy").agg(profit=("profit", "mean"), service_A=("service_A", "mean"), service=("service", "mean"),
                                worst_zone=("worst_zone_service", "mean"), max_depriv=("max_deprivation", "mean"),
                                p95_ms=("p95_ms", "median"), H_mean=("H_mean", "mean") if "H_mean" in e else ("profit", "size"))
    return e, a


def frontier_gain(a, base, cand, ycol):
    """Gain of each candidate over the baseline family's Pareto frontier at matched profit.
    Frontier = Pareto-efficient baseline configs (higher profit AND higher y dominate; for max_depriv lower y is better).
    Candidates with profit above the best baseline are compared with the max-profit efficient baseline point (a conservative
    dominance comparison); below the lowest baseline profit: NaN (no extrapolation).
    [Deviation note 2026-10-20: the hashed plan said 'interpolate'; it did not foresee candidates above the baseline profit range
    or a non-monotone frontier. This rule was fixed before any idea-5/idea-7 validation result was seen.]"""
    sign = -1.0 if ycol == "max_depriv" else 1.0
    b = a.loc[base, ["profit", ycol]].copy(); b["y"] = sign * b[ycol]
    eff = b[[not ((b.profit >= r.profit) & (b.y >= r.y) & ((b.profit > r.profit) | (b.y > r.y))).any() for _, r in b.iterrows()]].sort_values("profit")
    out = {}
    for c in cand:
        P = a.loc[c, "profit"]; y = sign * a.loc[c, ycol]
        if P < eff.profit.min(): out[c] = np.nan; continue
        yb = eff.y.iloc[-1] if P >= eff.profit.max() else np.interp(P, eff.profit.values, eff.y.values)
        out[c] = sign * (y - yb)
    return pd.Series(out)


if __name__ == "__main__":
    pd.set_option("display.width", 250)
    res = {}
    if glob.glob(os.path.join(ROOT, "raw_results/stage2/s2_idea1*.csv")):
        r, m = load("raw_results/stage2/s2_idea[15]*.csv"); e, a = per_policy(r, m)
        base = ["cusum_smpc"] + [p for p in a.index if p.startswith("sw")]
        fams = {"idea1": ([p for p in a.index if p.startswith(("lexi", "hard"))], "service_A"),
                "idea5": ([p for p in a.index if p.startswith("fairdebt")], "worst_zone")}
        for col in ["service_A", "worst_zone", "max_depriv"]:
            a[f"gain_{col}_vs_sw_frontier"] = frontier_gain(a, base, [p for p in a.index if p not in base], col)
        a["family"] = ["baseline" if p in base else ("static_floor" if p.startswith("fairfloor") else "candidate") for p in a.index]
        a.round(4).to_csv(os.path.join(OUT, "stage2_service_fairness_frontier.csv")); print(a.round(4).sort_values("profit").to_string())
        for key, (cand, col) in fams.items():
            if not cand: continue
            g = a.loc[cand, f"gain_{col}_vs_sw_frontier"].dropna()
            best = g.idxmax() if len(g) else a.loc[cand, "profit"].idxmax()
            Pb = a.loc[best, "profit"]; bb = a.loc[base]; ref = bb[bb.profit >= Pb].profit.idxmin() if (bb.profit >= Pb).any() else bb.profit.idxmax()
            pr = {met: paired(e, best, ref, met, by_scenario=False).iloc[0][["mean_diff", "t_lo", "t_hi"]].to_dict()
                  for met in ["profit", "service_A", "worst_zone_service", "max_deprivation"]}
            res[key] = dict(candidate=best, ref=ref, frontier_gain_pp=100 * float(a.loc[best, f"gain_{col}_vs_sw_frontier"]), metric=col, paired_validation=pr)
            print(key, json.dumps(res[key], indent=1, default=float))
    if glob.glob(os.path.join(ROOT, "raw_results/stage2/s2_idea2*.csv")):
        r, m = load("raw_results/stage2/s2_idea2*.csv"); e, a = per_policy(r, m)
        a.round(4).to_csv(os.path.join(OUT, "stage2_idea2.csv")); print(a.round(4).sort_values("profit").to_string())
        tr = [p for p in a.index if p.startswith("travel")]; fx = [p for p in a.index if p.startswith("fixH")]
        best = a.loc[tr, "profit"].idxmax(); Hb = a.loc[best, "H_mean"]
        ref = min(fx, key=lambda p: abs(int(p[4:]) - Hb))
        pr = {met: paired(e, best, ref, met, by_scenario=False).iloc[0][["mean_diff", "t_lo", "t_hi"]].to_dict() for met in ["profit", "service_A"]}
        res["idea2"] = dict(candidate=best, H_mean=float(Hb), matched_fixed=ref, paired_validation=pr)
        print(json.dumps(res["idea2"], indent=1, default=float))
    json.dump(res, open(os.path.join(OUT, "stage2_selection.json"), "w"), indent=1, default=float)
