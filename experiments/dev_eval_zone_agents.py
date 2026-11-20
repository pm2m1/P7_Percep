"""Model selection on DEV seeds 20-24 only: student vs the teacher's existing dev results (raw_results/addons/screen/p03_*, A_lblmean_p50)."""
import sys, os, json, glob, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from multiprocessing import Pool
import experiments.run_v5 as R
W = sys.argv[1]; SC = ["stationary", "surge", "collapse", "drift", "shock_drift", "false_spike", "wrong_forecast", "correlated"]
C = {"est": "cusum", "cusum_h": 5.0, "H": 20, "S": 5, "sigma": 0.1, "unc": "fixed", "p_plan": 0.3, "wait_cost": 4.0, "prior": 0.5, "mode": "mean"}
jobs = [(sc, s, "za", {"kind": "zone_agents", **C, "weights": os.path.abspath(W)}, dict(city="nyc_brooklyn", tstep=3, tf=50, queue_p=0.3)) for sc in SC for s in range(20, 25)]
with Pool(2) as p: out = p.map(R.run_episode, jobs)
st = pd.DataFrame([dict(scenario=m["scenario"], seed=m["seed"], za=sum(x["profit"] for x in r), za_ab=m["q_abandoned"]) for r, m in out])
fs = [f for f in glob.glob(os.path.join(ROOT, "raw_results/addons/screen/p03_*.csv")) if not f.endswith("_meta.csv")]
t = pd.concat([pd.read_csv(f) for f in fs]); t = t[t.policy.isin(["A_lblmean_p50"])].groupby(["scenario", "seed"]).profit.sum().rename("teacher").reset_index()
tm = pd.concat([pd.read_csv(f.replace(".csv", "_meta.csv")) for f in fs]); tm = tm[tm.policy == "A_lblmean_p50"][["scenario", "seed", "q_abandoned"]].rename(columns={"q_abandoned": "t_ab"})
d = st.merge(t, on=["scenario", "seed"]).merge(tm, on=["scenario", "seed"])
print(d.groupby("scenario")[["za", "teacher", "za_ab", "t_ab"]].mean().round(0).to_string())
print("ratio profit", round(d.za.mean() / d.teacher.mean(), 4), "abandon ratio", round(d.za_ab.mean() / d.t_ab.mean(), 3))
