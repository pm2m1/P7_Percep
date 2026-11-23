#!/bin/bash
# dev-seed (20-24) fingerprint check of the recovered diagnostic against October's dev numbers; cloud x86
cd /home/claude/tourn/perceptron_p7_innovation_tournament; export RL4AMOD_DIR=/home/claude/work/RL4AMOD
for sc in stationary surge collapse drift shock_drift false_spike wrong_forecast correlated; do
  out=raw_results/auditdev/ad_${sc}.csv; [ -f $out ] && continue
  /home/claude/work/.venv311/bin/python -W ignore experiments/run_audit.py --policies configs/auditfix/auditfix.json:stale_K5,diag_pax_fresh_K5,diag_reb_fresh_K5 --scenarios $sc --seeds 20-24 --queue-p 0.3 --jobs 2 --out raw_results/auditdev/ad_${sc}_tmp.csv \
   && mv raw_results/auditdev/ad_${sc}_tmp_meta.csv raw_results/auditdev/ad_${sc}_meta.csv && mv raw_results/auditdev/ad_${sc}_tmp_manifest.json raw_results/auditdev/ad_${sc}_manifest.json && mv raw_results/auditdev/ad_${sc}_tmp.csv $out
done
/home/claude/work/.venv311/bin/python - <<'P'
import glob, pandas as pd
def load(pat):
    fs=[f for f in glob.glob(pat) if not f.endswith("_meta.csv") and "_tmp" not in f]
    E=pd.concat([pd.read_csv(f) for f in fs]); M=pd.concat([pd.read_csv(f.replace(".csv","_meta.csv")) for f in fs])
    return E.groupby(["scenario","seed","policy"]).profit.sum().reset_index().merge(M[["scenario","seed","policy","q_abandoned"]])
c=load("raw_results/fix1r/dev_*.csv"); c=c[c.policy=="final_qA"]; e=load("raw_results/auditdev/ad_*.csv")
for p,g in e.groupby("policy"): print(p, round(100*g.profit.mean()/c.profit.mean(),2), round(100*(g.q_abandoned.mean()/c.q_abandoned.mean()-1),1))
print("October dev: stale K5 98.2/+17.6, pax_fresh 99.4/+3.5, reb_fresh 98.7/+13.7")
P
