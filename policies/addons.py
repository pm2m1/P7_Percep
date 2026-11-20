"""Round-2 add-ons on top of QueueAware-MPC (idea 7, selected). All share the base TreeQMPC, which is QueueAware-MPC
solved with policies/mpc_lp_tree.py (same model; IPM solver, as in S3b). Every option defaults to OFF -> TreeQMPC.

A  HedgeQMPC   : after a CUSUM alarm, each zone keeps two hypotheses -- "shift is real" (post-alarm level theta1) vs
                 "false alarm" (pre-alarm level theta0). pi_i = P(real | last `win` steps) by a Poisson likelihood ratio with
                 prior pi0. Scenarios draw each zone's level from {theta1, theta0} with prob pi_i (stratified), and while any
                 zone is undecided (pi in [lo, hi]) the rebalancing of the first `kr` steps is shared by all scenarios
                 (cars are committed only to moves that are good under both futures).
B  CensorQMPC  : riders who see no idle car may not book (simulator option --censor-h). The detector is fed demand
                 de-censored with the booking-elasticity h_assumed: y = y_obs if y_obs <= idle else (y_obs - h idle)/(1 - h).
C  EventQMPC   : zone agents run their own detectors every step; a global replan happens only on an event
                 (new alarm in any zone, a zone backlog jump, or plan age >= k_max). Between replans each zone matches
                 riders greedily and executes its stored rebalancing plan (scaled to the cars it actually has).
D  PatienceQMPC: per-zone abandonment probability learned online from (noisy) observed cancellations, Beta prior with
                 forgetting factor; the learned per-zone p replaces the fixed p_plan in the LP."""
import numpy as np
from policies.policies_v3 import TournamentMPC, make_v3
from policies.policies import greedy_match, Obs
from policies.mpc_lp_tree import solve_mpc_tree


class TreeQMPC(TournamentMPC):
    def __init__(self, p_plan=0.3, wait_cost=4.0, **kw):
        super().__init__(**kw); self.p_plan, self.wc = p_plan, wait_cost
        self.stats.update(n_solves=0, n_steps=0, msgs=0, reb_shared_steps=0, pi_trace=[])

    def p_vec(self, o): return self.p_plan

    def scen(self, o, H, S): return self.forecast(o, H, S), None, 1

    def solve(self, o):
        H, S = self.H, self.S
        D, w, kr = self.scen(o, H, S)
        pax, reb, info = solve_mpc_tree(o.arr, o.t, o.acc, o.dacc[:H + 1], D, H, self.p_vec(o), self.wc, scen_w=w, reb_shared=kr)
        self.solve_times.append(info["solve_s"]); self.stats["n_solves"] += 1
        if kr > 1: self.stats["reb_shared_steps"] += 1
        if pax is None:
            self.fail += 1; pax = greedy_match(o.acc, o.Dnow, o.arr.price[o.t]); reb = np.zeros_like(pax); info["reb_plan"] = None
        return pax, reb, info

    def plan(self, env, o):
        self.update(o); self.stats["n_steps"] += 1; self.stats["msgs"] += 2 * o.arr.n
        pax, reb, _ = self.solve(o)
        return pax, reb


# ---------------- A: learning-aware hedging
class HedgeQMPC(TreeQMPC):
    def __init__(self, pi0=0.5, win=3, kr=2, lo=0.1, hi=0.9, **kw):
        super().__init__(**kw); self.pi0, self.win, self.kr, self.lo, self.hi = pi0, int(win), int(kr), lo, hi
        self.th0 = None; self.last_alarm = None

    def update(self, o):
        n = o.arr.n
        prev = self.theta(o) if self.det is not None else np.ones(n)
        super().update(o)
        if self.th0 is None: self.th0 = np.ones(n); self.last_alarm = [None] * n
        for i in range(n):
            a = self.det[i].alarmed_at
            if a is not None and a != self.last_alarm[i]:
                self.th0[i] = prev[i]; self.last_alarm[i] = a          # level believed just before this alarm

    def post(self, o):
        n = o.arr.n; th1 = self.theta(o); t = o.t; pi = np.ones(n)
        if self.th0 is None: return pi, th1, th1
        lo_t = max(0, t - self.win + 1); y = o.yhist[lo_t:t + 1]; lam = o.prof[lo_t:t + 1].sum(2)
        for i in range(n):
            if self.last_alarm[i] is None or abs(th1[i] - self.th0[i]) < 1e-6: continue
            t1, t0 = max(th1[i], 1e-3), max(self.th0[i], 1e-3)
            llr = float((y[:, i] * np.log(t1 / t0) - (t1 - t0) * lam[:, i]).sum())
            pi[i] = 1.0 / (1.0 + np.exp(-(np.log(self.pi0 / (1 - self.pi0)) + np.clip(llr, -50, 50))))
        return pi, th1, self.th0

    def scen(self, o, H, S):
        n = o.arr.n; pi, th1, th0 = self.post(o); self.stats["pi_trace"].append(float(pi.min()))
        u = (np.argsort(self.rng.random((S, n)), 0) + self.rng.random((S, n))) / S        # stratified per zone
        lev = np.where(u < pi[None], th1[None], th0[None])
        fac = lev * np.exp(-self.sigma ** 2 / 2 + self.sigma * self.rng.normal(size=(S, n)))
        base = o.prof[o.t + 1:o.t + H]; D = np.zeros((S, H, n, n)); D[:, 0] = o.Dnow
        for s in range(S): D[s, 1:] = self.rng.poisson(base * fac[s][None, :, None])
        undecided = bool(((pi > self.lo) & (pi < self.hi)).any())
        return D, None, (self.kr if undecided else 1)


# ---------------- B: censoring-aware detection
class CensorQMPC(TreeQMPC):
    def __init__(self, h_assumed=0.5, **kw):
        super().__init__(**kw); self.h = h_assumed

    def update(self, o):
        y = o.yhist[o.t].astype(float); idle = o.acc
        yc = np.where(y <= idle, y, (y - self.h * idle) / (1 - self.h)) if self.h > 0 else y
        yh = o.yhist.astype(float).copy(); yh[o.t] = yc
        super().update(Obs(o.t, o.acc, o.dacc, o.Dnow, yh, o.prof, o.arr))


# ---------------- C: event-triggered multi-agent replanning
class EventQMPC(TreeQMPC):
    def __init__(self, k_max=5, backlog_jump=0.5, **kw):
        super().__init__(**kw); self.kmax, self.bj = int(k_max), backlog_jump
        self.plan_reb = None; self.t_plan = -99; self.n_alarms_seen = 0; self.prev_backlog = None

    def plan(self, env, o):
        self.update(o); n = o.arr.n; self.stats["n_steps"] += 1
        backlog = o.Dnow.sum(1) - o.yhist[o.t]
        jump = self.prev_backlog is not None and bool((backlog > (1 + self.bj) * self.prev_backlog + 5).any())
        self.prev_backlog = backlog
        new_alarm = len(self.alarms) > self.n_alarms_seen; self.n_alarms_seen = len(self.alarms)
        age = o.t - self.t_plan
        self.stats["msgs"] += int(new_alarm) + int(jump)                       # event bits sent by zone agents
        if self.plan_reb is None or age >= self.kmax or new_alarm or jump or age >= len(self.plan_reb):
            pax, reb, info = self.solve(o); self.plan_reb = info.get("reb_plan"); self.t_plan = o.t
            self.stats["msgs"] += 2 * n                                         # state upload + plan download
            return pax, reb
        pax = greedy_match(o.acc, o.Dnow, o.arr.price[o.t])                    # local matching by each zone agent
        reb = self.plan_reb[age].copy()
        avail = np.maximum(o.acc - pax.sum(1), 0.0); out = reb.sum(1)
        scale = np.where(out > avail, avail / np.maximum(out, 1e-9), 1.0)
        return pax, reb * scale[:, None]


# ---------------- D: learned patience
class PatienceQMPC(TreeQMPC):
    def __init__(self, a0=3.0, b0=7.0, gamma=0.8, per_zone=True, **kw):
        super().__init__(**kw); self.a0, self.b0, self.g, self.pz = a0, b0, gamma, per_zone
        self.A = None; self.B = None

    def observe_queue(self, aband_obs, at_risk):
        if self.A is None: self.A = np.zeros(len(at_risk)); self.B = np.zeros(len(at_risk))
        self.A = self.g * self.A + aband_obs; self.B = self.g * self.B + np.maximum(at_risk - aband_obs, 0.0)

    def p_vec(self, o):
        if self.A is None: return self.p_plan
        if self.pz: p = (self.a0 + self.A) / (self.a0 + self.b0 + self.A + self.B)
        else: p = np.full(o.arr.n, (self.a0 + self.A.sum()) / (self.a0 + self.b0 + self.A.sum() + self.B.sum()))
        self.stats.setdefault("p_trace", []).append(float(np.mean(p)))
        return np.clip(p, 0.01, 0.99)


KINDS = {"tree_qmpc": TreeQMPC, "hedge_qmpc": HedgeQMPC, "censor_qmpc": CensorQMPC, "event_qmpc": EventQMPC, "patience_qmpc": PatienceQMPC}


def make_v4(spec, seed):
    if spec.get("kind") in KINDS:
        s = dict(spec); k = s.pop("kind"); return KINDS[k](seed=seed, **s)
    return make_v3(spec, seed)
