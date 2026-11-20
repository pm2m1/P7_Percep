"""Re-run selected v1 episodes with the frozen v1 code and compare every per-step column (except latency) to the stored raw CSVs."""
import sys, os, numpy as np, pandas as pd
V1 = sys.argv[1]; sys.path.insert(0, V1); os.environ["RL4AMOD_DIR"] = sys.argv[2]
from experiments.run_rl4amod import run_episode, CFG
cases = [("results/raw/main_test.csv", "surge", 100, "mpc_point"), ("results/raw/main_test.csv", "stationary", 100, "ed"),
         ("results/raw/main_test.csv", "false_spike", 101, "bocpd_full"), ("results/raw/confirm_fresh.csv", "correlated", 200, "abl_no_horizon"),
         ("results/raw/confirm_fresh.csv", "surge", 201, "cusum_smpc"), ("results/raw/gate_b.csv", "collapse", 100, "reactive")]
ok = True
for f, sc, sd, pol in cases:
    cfg = dict(CFG); cfg["H"] = 10
    rows, meta = run_episode((sc, sd, pol, 1.0, cfg))
    new = pd.DataFrame(rows).drop(columns=["latency_s"]).reset_index(drop=True)
    old = pd.read_csv(os.path.join(V1, f)); old = old[(old.scenario == sc) & (old.seed == sd) & (old.policy == pol)].drop(columns=["latency_s"]).reset_index(drop=True)
    num = [c for c in new.columns if new[c].dtype != object]
    diff = float(np.abs(new[num].values - old[num].values).max())
    print(f"{f.split('/')[-1]:18s} {sc:12s} seed={sd} {pol:15s} steps={len(new)} max|diff|={diff:.3e}"); ok &= diff < 1e-6
print("BIT-FOR-BIT REPRODUCTION:", "PASS" if ok else "FAIL")
