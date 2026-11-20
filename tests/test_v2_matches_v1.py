"""Deterministic v2 policies must reproduce v1 per-step results exactly on the same (scenario, seed)."""
import sys, os, json, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from experiments.run_v2 import run_episode
V1 = sys.argv[1]
specs = json.load(open(os.path.join(ROOT, "configs/policies_v1_equivalent.json")))
cfg = dict(city="nyc_brooklyn", tstep=3, tf=50)
cases = [("main_test.csv", "surge", 100, "mpc_point"), ("main_test.csv", "correlated", 101, "oracle_pf"), ("main_test.csv", "shock_drift", 102, "mpc_ewma"),
         ("main_test.csv", "collapse", 103, "cusum_mpc"), ("gate_b.csv", "stationary", 104, "ed"), ("gate_b.csv", "surge", 105, "reactive")]
ok = True
for f, sc, sd, p in cases:
    rows, meta, _ = run_episode((sc, sd, p, specs[p], cfg))
    new = pd.DataFrame(rows); old = pd.read_csv(os.path.join(V1, "results/raw", f)); old = old[(old.scenario == sc) & (old.seed == sd) & (old.policy == p)]
    cols = ["requests", "served", "served_A", "req_A", "revenue", "pax_cost", "reb_cost", "profit", "idle", "transit"]
    d = float(np.abs(new[cols].values - old[cols].values).max()); ok &= d < 1e-6
    print(f"{sc:12s} {sd} {p:10s} max|v2-v1|={d:.2e} profit v2={new.profit.sum():.1f} v1={old.profit.sum():.1f}")
print("V2 == V1 (deterministic policies):", "PASS" if ok else "FAIL")
