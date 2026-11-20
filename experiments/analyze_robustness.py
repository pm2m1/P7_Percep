"""Protocol C: structural robustness on Brooklyn (seeds 500-509): fleet x0.7 / x1.3, shock size x0.5 / x1.5."""
import sys, os, glob, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.stats_v2 import episodes, paired
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "results/robustness/*.csv"))):
    if f.endswith(("_meta.csv", "summary.csv")): continue
    cond = os.path.basename(f)[:-4]; e = episodes(f)
    for ref in ("cusum_smpc", "mpc_point", "reactive"):
        for m in ("profit", "service_A"):
            d = paired(e, "bocpd_smpc", ref, m); d["condition"] = cond; rows.append(d)
R = pd.concat(rows); R.to_csv(os.path.join(ROOT, "results/robustness/robustness_summary.csv"), index=False)
x = R[R.metric == "profit"].copy(); x["cell"] = x.mean_diff.round(0).astype(int).astype(str) + " [" + x.t_lo.round(0).astype(int).astype(str) + "," + x.t_hi.round(0).astype(int).astype(str) + "]"
pd.set_option("display.width", 250); print(x.pivot_table(index=["condition", "scenario"], columns="ref", values="cell", aggfunc="first").to_string())
y = R[R.metric == "service_A"]; print(y.pivot_table(index=["condition", "scenario"], columns="ref", values="mean_diff").round(3).to_string())
