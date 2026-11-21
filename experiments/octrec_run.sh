#!/bin/bash
# usage: octrec_run.sh CONFIG POLICIES PREFIX   (dev seeds 20-24, 8 regimes, resumable)
cd /home/claude/tourn/perceptron_p7_innovation_tournament; export RL4AMOD_DIR=/home/claude/work/RL4AMOD
for sc in stationary surge collapse drift shock_drift false_spike wrong_forecast correlated; do
  out="raw_results/octrec/${3}_${sc}.csv"; [ -f "$out" ] && continue
  /home/claude/work/.venv311/bin/python -W ignore experiments/run_oct.py --policies "$1:$2" --scenarios $sc --seeds 20-24 --queue-p 0.3 --jobs 2 --out "raw_results/octrec/${3}_${sc}_tmp.csv" \
   && mv raw_results/octrec/${3}_${sc}_tmp_meta.csv raw_results/octrec/${3}_${sc}_meta.csv && mv raw_results/octrec/${3}_${sc}_tmp_manifest.json raw_results/octrec/${3}_${sc}_manifest.json && mv raw_results/octrec/${3}_${sc}_tmp.csv $out
done; echo DONE $3
