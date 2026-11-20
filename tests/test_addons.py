"""Round-2 correctness: (1) tree LP with uniform weights, reb_shared=1, scalar p == frozen queue LP (objective);
(2) per-origin p vector equal to scalar gives same objective; (3) reb_shared>1 objective <= unshared (more constraints);
(4) run_v4 with every add-on OFF reproduces run_v3 (same policy, same env) when censor_h=0 and no p-shift;
(5) censor env: passenger conservation holds with hidden riders accounted separately."""
import os, sys, json, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from simulator_patches.bridge import build_env, Arrays, draw_demand, install_demand, RL4AMOD
from experiments.run_v2 import zones_for, multiplier
from policies.mpc_lp_queue import solve_mpc_queue
from policies.mpc_lp_tree import solve_mpc_tree
import experiments.run_v3 as R3, experiments.run_v4 as R4
os.chdir(RL4AMOD)
env = build_env("nyc_brooklyn", 3, 50); arr = Arrays(env); Z = zones_for(arr, 50)
m, mf = multiplier("surge", arr.n, arr.Tm, Z); D = draw_demand(arr, m, 7); env.reset_old(); install_demand(env, arr, D)
t = 0; acc = np.array([env.acc[i][0] for i in range(arr.n)], float); dacc = np.array([[env.dacc[i][k] for i in range(arr.n)] for k in range(32)])
rng = np.random.default_rng(0); H = 12
Ds = np.stack([np.concatenate([D[t][None], rng.poisson(arr.lam[t + 1:t + H])], 0) for _ in range(4)]).astype(float)
_, _, a = solve_mpc_queue(arr, t, acc, dacc[:H + 1], Ds, H, 0.3, 4.0, time_limit=120)
_, _, b = solve_mpc_tree(arr, t, acc, dacc[:H + 1], Ds, H, 0.3, 4.0)
_, _, c = solve_mpc_tree(arr, t, acc, dacc[:H + 1], Ds, H, np.full(arr.n, 0.3), 4.0)
_, _, d = solve_mpc_tree(arr, t, acc, dacc[:H + 1], Ds, H, 0.3, 4.0, reb_shared=3)
ok1 = abs(a["obj"] - b["obj"]) < 1e-5 * abs(a["obj"]); ok2 = abs(b["obj"] - c["obj"]) < 1e-6 * abs(b["obj"]); ok3 = d["obj"] <= b["obj"] + 1e-6
print(f"(1) queue LP {a['obj']:.4f} vs tree LP {b['obj']:.4f}: {ok1}\n(2) vector p: {ok2}\n(3) shared reb obj {d['obj']:.4f} <= {b['obj']:.4f}: {ok3}")
spec = {"kind": "queue_mpc", "est": "cusum", "cusum_h": 5.0, "H": 20, "S": 5, "sigma": 0.1, "unc": "fixed", "p_plan": 0.3, "wait_cost": 4.0}
cfg = dict(city="nyc_brooklyn", tstep=3, tf=50, queue_p=0.3)
r3, m3 = R3.run_episode(("surge", 21, "x", spec, cfg)); r4, m4 = R4.run_episode(("surge", 21, "x", spec, {**cfg, "censor_h": 0.0, "p_shift": None}))
p3 = sum(x["profit"] for x in r3); p4 = sum(x["profit"] for x in r4); ok4 = abs(p3 - p4) < 1e-6 and abs(m3["q_abandoned"] - m4["q_abandoned"]) < 1e-6
print(f"(4) run_v4 == run_v3 with options off: {p3:.2f} vs {p4:.2f}: {ok4}")
r5, m5 = R4.run_episode(("surge", 21, "x", {"kind": "tree_qmpc", "est": "cusum", "cusum_h": 5.0, "H": 20, "S": 5, "sigma": 0.1, "unc": "fixed"},
                         {**cfg, "censor_h": 0.5, "p_shift": None}))
tot = sum(x["requests"] for x in r5); ok5 = abs(m5["q_conservation_err_v4"]) < 1e-6 and abs(m5["q_arrivals"] + m5["q_hidden"] - tot) < 1e-6
print(f"(5) censor env: hidden={m5['q_hidden']:.0f} arrivals_obs={m5['q_arrivals']:.0f} true={tot:.0f} cons_err={m5['q_conservation_err_v4']:.2e}: {ok5}")
print("ROUND-2 TESTS:", "PASS" if all([ok1, ok2, ok3, ok4, ok5]) else "FAIL")
