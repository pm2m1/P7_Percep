"""Line-by-line PuLP port of RL4AMOD src/cplex_mod/MPC.mod (OPL), used ONLY for parity testing.
Inputs are built exactly as in RL4AMOD src/algos/MPC.py (macro branch)."""
import pulp
from collections import defaultdict


def upstream_inputs(env, T, oracle=True):
    t = env.time
    if oracle:
        demandAttr = [(i, j, tt, env.demand[i, j][tt], env.demandTime[i, j][tt], env.price[i, j][tt])
                      for i, j in env.demand for tt in range(t, t + T) if env.demand[i, j][tt] > 1e-3]
    else:
        demandAttr = [(i, j, tt, round(env.scenario.demand_input[i, j][tt]), env.demandTime[i, j][tt], env.price[i, j][tt])
                      for i, j in env.scenario.demand_input for tt in range(t, t + T) if env.scenario.demand_input[i, j][tt] > 1e-3]
    accTuple = [(n, env.acc[n][t]) for n in env.acc]
    daccTuple = [(n, tt, env.dacc[n][tt]) for n in env.acc for tt in range(t, t + T)]
    edgeAttr = [(i, j, env.rebTime[i, j][t]) for i, j in env.edges]
    return t, T, env.beta, demandAttr, edgeAttr, accTuple, daccTuple


def solve_opl_port(t0, T, beta, demandAttr, edgeAttr, accInitTuple, daccAttr):
    tf = t0 + T
    edge = [(i, j) for (i, j, _) in edgeAttr]
    tt = {(i, j): int(v) for (i, j, v) in edgeAttr}
    region = [i for (i, _) in accInitTuple]
    accInit = {i: v for (i, v) in accInitTuple}
    dacc = defaultdict(float)
    for (i, t, v) in daccAttr: dacc[i, t] = v
    dE = {(i, j, t): (v, ttm, p) for (i, j, t, v, ttm, p) in demandAttr}
    m = pulp.LpProblem("MPC", pulp.LpMaximize)
    dF = {(e, t): pulp.LpVariable(f"d_{e[0]}_{e[1]}_{t}", lowBound=0) for e in edge for t in range(t0, tf)}
    rF = {(e, t): pulp.LpVariable(f"r_{e[0]}_{e[1]}_{t}", lowBound=0) for e in edge for t in range(t0, tf)}
    acc = {(i, t): pulp.LpVariable(f"a_{i}_{t}", lowBound=0) for i in region for t in range(t0, tf + 1)}
    m += (pulp.lpSum(dF[(k[0], k[1]), k[2]] * v[2] for k, v in dE.items())
          - beta * pulp.lpSum(rF[e, t] * tt[e] for e in edge for t in range(t0, tf))
          - beta * pulp.lpSum(dF[(k[0], k[1]), k[2]] * v[1] for k, v in dE.items() if (k[0], k[1]) in tt))
    for t in range(t0, tf):
        for i in region:
            m += (acc[i, t + 1] == acc[i, t] - pulp.lpSum(dF[e, t] + rF[e, t] for e in edge if e[0] == i)
                  + pulp.lpSum(dF[(k[0], k[1]), k[2]] for k, v in dE.items() if k[1] == i and k[2] + v[1] == t)
                  + pulp.lpSum(rF[e, t - tt[e]] for e in edge if e[1] == i and t - tt[e] >= t0) + dacc[i, t])
            m += pulp.lpSum(dF[e, t] + rF[e, t] for e in edge if e[0] == i) <= acc[i, t]
            if t == t0:
                m += acc[i, t] == accInit[i]
        for e in edge:
            if (e[0], e[1], t) in dE:
                m += dF[e, t] <= dE[(e[0], e[1], t)][0]
            else:
                m += dF[e, t] == 0
    st = m.solve(pulp.PULP_CBC_CMD(msg=False))
    return pulp.LpStatus[st], pulp.value(m.objective), {e: (dF[e, t0].value(), rF[e, t0].value()) for e in edge}
