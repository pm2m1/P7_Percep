"""Resumable driver for add-on screening/validation (decisions/addons_screening_plan.md). One run_v4 call per (job, scenario).
usage: python experiments/run_addons_resumable.py STAGE MAX_SECONDS    STAGE in {screen, validate:<comma policy list>}"""
import os, sys, subprocess, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); os.chdir(ROOT)
SC = ["stationary", "surge", "collapse", "drift", "shock_drift", "false_spike", "wrong_forecast", "correlated"]
F = "configs/addons_v4.json"
stage = sys.argv[1]; limit = float(sys.argv[2]); t0 = time.time()
if stage == "screen":
    seeds = "20-24"; out = "raw_results/addons/screen"
    JOBS = [("p03", "q2,A_lbl_p50,A_lbl_p30,A_lblmean_p50,C_ma_K3,C_ma_K5,C_ma_K10,C_ma_K5_noevent", ["--queue-p", "0.3"]),
            ("balk30", "q2,B_cens_k30,B_cens_k15", ["--queue-p", "0.3", "--balk-kappa", "0.3"]),
            ("p06", "q2,D_pat", ["--queue-p", "0.6"]),
            ("p015", "q2,D_pat", ["--queue-p", "0.15"])]
else:
    seeds = "920-939"; out = "raw_results/addons/validate"
    JOBS = [tuple(j.split("|")[:2]) + (j.split("|")[2].split(),) for j in stage.split(":", 1)[1].split(";")]
os.makedirs(out, exist_ok=True)
for env, pols, extra in JOBS:
    for sc in SC:
        f = f"{out}/{env}_{sc}.csv"
        if os.path.exists(f.replace(".csv", "_manifest.json")): continue
        if time.time() - t0 > limit: print("time limit; re-launch", flush=True); sys.exit(0)
        cmd = [sys.executable, "experiments/run_v4.py", "--policies", f"{F}:{pols}", "--scenarios", sc, "--seeds", seeds, "--out", f, "--jobs", "2"] + extra
        t1 = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
        print(f"{env} {sc} rc={r.returncode} {time.time()-t1:.0f}s", flush=True)
        if r.returncode: print(r.stderr[-2000:], flush=True); sys.exit(1)
print("STAGE DONE", flush=True)
