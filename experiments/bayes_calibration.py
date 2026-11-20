"""Posterior-predictive calibration on the actual simulator demand traces (RL4AMOD Brooklyn profile, injected scenarios).
For every zone, step t and lead k in {1,5}: predictive distribution of the zone's request count y_{t+k} given y_{<=t}.
Predictors (each exactly the distribution the corresponding controller samples its scenarios from):
  point      : Poisson(lam_{t+k})                                   (point MPC)
  fixed_s    : Poisson(lam * LogNormal(-s^2/2, s)), s=0.25           (v1 SMPC / CUSUM-SMPC / EWMA-SMPC spread, theta from estimator)
  ewma       : fixed_s around the EWMA ratio
  cusum      : fixed_s around the CUSUM-reset ratio
  bocpd      : run-length mixture of NegBin(a_r, b_r/lam)              (BOCPD-SMPC; ignores changes after t, see math spec)
Metrics: mean log predictive score, central 80%/95% interval coverage (randomised PIT for discrete data), split by count level.
Seeds 0-9 (dev). Writes results/bayes/calibration.csv"""
import os, sys, numpy as np, pandas as pd
from scipy import stats
from scipy.special import gammaln, logsumexp
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
from simulator_patches.bridge import build_env, Arrays, draw_demand, RL4AMOD
from experiments.run_v2 import zones_for, multiplier
from detector.detectors import BOCPD, PoissonCUSUM, EWMARatio

SIG = 0.25; MC = 400
os.chdir(RL4AMOD)
env = build_env(tf=50); arr = Arrays(env); n = arr.n; Z = zones_for(arr, 50)
gh_x, gh_w = np.polynomial.hermite_e.hermegauss(40); gh_w = gh_w / gh_w.sum()   # lognormal mixing via Gauss-Hermite


def lognorm_mix_pmf_cdf(y, mu):
    rates = mu * np.exp(-SIG ** 2 / 2 + SIG * gh_x)
    return (gh_w * stats.poisson.pmf(y, rates)).sum(), (gh_w * stats.poisson.cdf(y, rates)).sum(), (gh_w * stats.poisson.cdf(y - 1, rates)).sum()


def nbmix(y, p, a, b, lam):
    lam = max(lam, 1e-9); q = b / (b + lam)
    pm = (p * stats.nbinom.pmf(y, a, q)).sum(); cm = (p * stats.nbinom.cdf(y, a, q)).sum(); cm1 = (p * stats.nbinom.cdf(y - 1, a, q)).sum()
    return pm, cm, cm1


rows = []
rng = np.random.default_rng(0)
for kind in ["stationary", "surge", "collapse", "drift", "false_spike", "correlated"]:
    m, mf = multiplier(kind, n, arr.Tm, Z)
    for seed in range(10):
        D = draw_demand(arr, m, seed); Y = D[:50].sum(2); L = (arr.lam * mf[:, :, None])[:60].sum(2)
        bo = [BOCPD(4, 4, 0.01) for _ in range(n)]; cu = [PoissonCUSUM(h=5.0) for _ in range(n)]; ew = [EWMARatio(0.3) for _ in range(n)]
        for t in range(49):
            for i in range(n):
                bo[i].update(Y[t, i], L[t, i]); cu[i].update(Y[t, i], L[t, i]); ew[i].update(Y[t, i], L[t, i])
            for k in (1, 5):
                if t + k >= 50: continue
                for i in range(n):
                    lam = L[t + k, i]; y = Y[t + k, i]
                    if lam <= 0.05: continue
                    res = {}
                    pm = stats.poisson.pmf(y, lam); res["point"] = (pm, stats.poisson.cdf(y, lam), stats.poisson.cdf(y - 1, lam))
                    res["fixed_s"] = lognorm_mix_pmf_cdf(y, lam)
                    res["ewma"] = lognorm_mix_pmf_cdf(y, lam * ew[i].theta())
                    res["cusum"] = lognorm_mix_pmf_cdf(y, lam * cu[i].theta())
                    p = bo[i].p; res["bocpd"] = nbmix(y, p, bo[i].a, bo[i].b, lam)
                    u = rng.uniform()
                    for name, (pmf, cdf, cdf1) in res.items():
                        pit = cdf1 + u * (cdf - cdf1)
                        rows.append(dict(scenario=kind, seed=seed, t=t, lead=k, zone=i, level="low(<2/step)" if lam < 2 else "high(>=2/step)",
                                         predictor=name, logscore=np.log(max(pmf, 1e-300)), in80=0.1 <= pit <= 0.9, in95=0.025 <= pit <= 0.975))
df = pd.DataFrame(rows)
out = os.path.join(ROOT, "results", "bayes"); os.makedirs(out, exist_ok=True)
s = df.groupby(["lead", "level", "predictor"]).agg(logscore=("logscore", "mean"), cov80=("in80", "mean"), cov95=("in95", "mean"), n=("in80", "size")).round(3)
s.to_csv(os.path.join(out, "calibration_summary.csv"))
s2 = df[df.lead == 1].groupby(["scenario", "predictor"]).agg(logscore=("logscore", "mean"), cov80=("in80", "mean"), cov95=("in95", "mean")).round(3)
s2.to_csv(os.path.join(out, "calibration_by_scenario_lead1.csv"))
pd.set_option("display.width", 200); print(s.to_string()); print(s2.unstack().to_string())
