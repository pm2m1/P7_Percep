"""EXPLORATORY diagnosis (after confirm results): why does the queue LP fail in Shenzhen? Times one queue-LP solve per city on a
recorded mid-episode state with NO time limit, serially, nothing else running."""
import os, sys, time, json, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from simulator_patches.bridge import build_env, Arrays, draw_demand, install_demand, RL4AMOD
from experiments.run_v2 import zones_for, multiplier
from policies.policies_v3 import make_v3
from policies.mpc_lp_queue import solve_mpc_queue
from policies.mpc_lp_v3 import solve_mpc
from policies.policies import Obs
os.chdir(RL4AMOD); out = []
for city in ["shenzhen_downtown_west"]:
    env = build_env(city, 3, 50); arr = Arrays(env); Z = zones_for(arr, 50)
    m, mf = multiplier("surge", arr.n, arr.Tm, Z); D = draw_demand(arr, m, 900); prof = arr.lam * mf[:, :, None]
    env.reset_old(); install_demand(env, arr, D); pol = make_v3({"kind": "mpc", "est": "none", "H": 20}, 0)
    while env.time < 16:
        t = env.time; acc = np.array([env.acc[i][t] for i in range(arr.n)], float)
        dacc = np.array([[env.dacc[i][t + k] for i in range(arr.n)] for k in range(32)])
        o = Obs(t, acc, dacc, D[t], D[:t + 1].sum(2), prof, arr); pax, reb = pol.plan(env, o)
        env.pax_step(paxAction=[float(pax[i, j]) for (i, j) in env.edges], CPLEXPATH="None")
        env.reb_step([float(reb[i, j]) if i != j else 0.0 for (i, j) in env.edges])
    t = env.time; acc = np.array([env.acc[i][t] for i in range(arr.n)], float)
    dacc = np.array([[env.dacc[i][t + k] for i in range(arr.n)] for k in range(32)]); rng = np.random.default_rng(0)
    Ds = np.stack([np.concatenate([D[t][None], rng.poisson(arr.lam[t + 1:t + 20])], 0) for _ in range(5)])
    t0 = time.perf_counter(); _, _, i0 = solve_mpc(arr, t, acc, dacc[:21], Ds, 20); b = time.perf_counter() - t0
    import scipy.optimize as so; _lp = so.linprog
    for meth in ["highs-ds", "highs-ipm"]:
      wc = 4.0; import policies.mpc_lp_queue as MQ; MQ.linprog = lambda *a, **k: _lp(*a, **{**k, "method": meth})
      if True:
        t0 = time.perf_counter(); _, _, inf = solve_mpc_queue(arr, t, acc, dacc[:21], Ds, 20, 0.3, wc, time_limit=600); el = time.perf_counter() - t0
        out.append(dict(method=meth, city=city, zones=arr.n, wait_cost=wc, base_lp_s=round(b, 3), queue_lp_s=round(el, 2), status=inf["status"], nvars=inf["nvars"]))
        print(out[-1], flush=True)
json.dump(out, open(os.path.join(ROOT, "raw_results/exploratory/diag_shenzhen_queue_lp_methods.json"), "w"), indent=1)
