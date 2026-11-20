"""EXPLORATORY (not preregistered): does a simple heuristic capture QueueAware-MPC's gain?  (threat-to-validity #2)
BacklogCarry-SMPC = frozen CUSUM-SMPC LP (no backlog variables), but each planning scenario's future demand is augmented with the
requests a myopic greedy match would leave unserved now, decayed by (1-p)^tau.  One fixed config, no tuning.
Runs on VALIDATION seeds 30-34 in the queue env p=0.3 so it is comparable with raw_results/stage2/s2_idea7_q03.csv (same seeds).
New code only; frozen files are imported, not modified (make_v3 is extended in this process before the pool forks)."""
import os, sys, json, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
import policies.policies_v3 as P
from policies.policies import greedy_match
import experiments.run_v3 as R


class BacklogCarryMPC(P.TournamentMPC):
    def __init__(self, p_plan=0.3, **kw):
        super().__init__(**kw); self.p_plan = p_plan

    def forecast(self, o, H, S):
        D = super().forecast(o, H, S)
        left = np.maximum(o.Dnow - greedy_match(o.acc, o.Dnow, o.arr.price[o.t]), 0.0)
        for tau in range(1, H): D[:, tau] = D[:, tau] + (1 - self.p_plan) ** tau * left
        return D


_inner = P.make_v3
def make_v3(spec, seed):
    if spec.get("kind") == "backlog_carry":
        s = dict(spec); s.pop("kind"); return BacklogCarryMPC(seed=seed, **s)
    return _inner(spec, seed)
P.make_v3 = make_v3; R.make_v3 = make_v3

if __name__ == "__main__":
    spec = {"q_backlog_carry": {"kind": "backlog_carry", "est": "cusum", "cusum_h": 5.0, "H": 20, "S": 5, "sigma": 0.1, "unc": "fixed", "p_plan": 0.3}}
    f = os.path.join(ROOT, "configs", "exploratory_backlog_carry.json"); json.dump(spec, open(f, "w"), indent=1)
    sys.argv = ["run_v3.py", "--policies", f, "--scenarios", "stationary,surge,collapse,drift,shock_drift,false_spike,wrong_forecast,correlated",
                "--seeds", "30-34", "--queue-p", "0.3", "--out", os.path.join(ROOT, "raw_results/exploratory/backlog_carry_q03_val.csv"), "--jobs", "2"]
    R.main()
