"""EXPLORATORY, POST-HOC (after the frozen Shenzhen secondary failed with 91% LP time-outs): re-run QueueAware-MPC in Shenzhen with
HiGHS interior point (highs-ipm) and a 60 s time limit (control step is 180 s). Frozen files are monkeypatched in-process, not edited.
Seeds 700-704 x 8 scenarios; reference = the frozen q_cusum_smpc results on the same seeds (raw_results/confirm/sz_queue_*)."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); sys.path.insert(0, ROOT)
import scipy.optimize as so
import policies.mpc_lp_queue as MQ
_lp = so.linprog
MQ.linprog = lambda *a, **k: _lp(*a, **{**k, "method": "highs-ipm", "options": {"time_limit": 60.0}})
import experiments.run_v3 as R
if __name__ == "__main__":
    sys.argv = ["run_v3.py", "--policies", os.path.join(ROOT, "configs/confirm_queue_shenzhen.json") + ":q_qmpc_wc4",
                "--scenarios", "stationary,surge,collapse,drift,shock_drift,false_spike,wrong_forecast,correlated", "--seeds", sys.argv[1],
                "--queue-p", "0.3", "--city", "shenzhen_downtown_west", "--out", os.path.join(ROOT, f"raw_results/exploratory/sz_qmpc_ipm_{sys.argv[1]}.csv"), "--jobs", "2"]
    R.main()
