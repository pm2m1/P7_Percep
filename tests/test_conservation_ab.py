"""A/B check of the upstream vehicle-loss diagnosis inside our harness: same demand trace, same policy,
fix_conservation False vs True. Also prints the exact upstream source lines involved."""
import sys, os, numpy as np
V1 = sys.argv[1]; R = sys.argv[2]; sys.path.insert(0, V1); os.environ["RL4AMOD_DIR"] = R
import simulator.bridge as B
src = open(os.path.join(R, "src/envs/sim/macro_env.py")).read().splitlines()
for k, l in enumerate(src, 1):
    if "self.paxFlow[i,j][t+self.demandTime[i,j][t]] =" in l.replace(" ", "").replace("self.paxFlow[i,j][t+self.demandTime[i,j][t]]=", "self.paxFlow[i,j][t+self.demandTime[i,j][t]] =") or "self.dacc[j][t+self.demandTime[i,j][t]] +=" in l:
        print(f"macro_env.py:{k}: {l.strip()}")
mpc = open(os.path.join(R, "src/algos/MPC.py")).read().splitlines()
for k, l in enumerate(mpc, 1):
    if "round(env.scenario.demand_input[i, j][tt])" in l or "for tt in range(t, t + self.T)" in l or 'self.cplexpath + "oplrun"' in l:
        print(f"MPC.py:{k}: {l.strip()}")
from policies.policies import greedy_match
os.chdir(R)
for fix in (False, True):
    env = B.build_env(tf=50); arr = B.Arrays(env)
    m, _ = B.multiplier("stationary", arr.n, arr.Tm, {"surge": [11, 6], "collapse": [5], "corr": [5]})
    D = B.draw_demand(arr, m, 100); env.reset_old(); B.install_demand(env, arr, D, fix_conservation=fix)
    fleet = sum(env.acc[i][0] for i in range(arr.n)); done = False; errs = []
    while not done:
        t = env.time; acc = np.array([env.acc[i][t] for i in range(arr.n)], float)
        pax = greedy_match(acc, D[t], arr.price[t])
        env.pax_step(paxAction=[float(pax[i, j]) for (i, j) in env.edges], CPLEXPATH="None")
        _, _, done, _ = env.reb_step([0.0] * len(env.edges))
        idle = sum(env.acc[i][t + 1] for i in range(arr.n))
        transit = sum(v for i in range(arr.n) for tt, v in env.dacc[i].items() if tt >= t + 1)
        errs.append(idle + transit - fleet)
    # with the upstream code dacc is still correct (+=), so idle+transit-fleet<0 means vehicles vanished from acc
    print(f"fix_conservation={fix}: final idle+in_transit-fleet = {errs[-1]:+.1f}, worst = {min(errs):+.1f} (fleet {fleet})")
