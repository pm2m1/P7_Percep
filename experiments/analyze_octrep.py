"""October-replication check (decisions/octrep_plan.md). usage: python experiments/analyze_octrep.py
Runs analyze_fix1r.main on raw_results/octrep/or (unchanged statistics), then compares with the October numbers as
reported in submission/october_chat_transcripts/ (seeds 1300-1319, x86 Linux, original code)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
from analyze_fix1r import main as fix1r_main

OCT = dict(central=124296.0, reactive=105288.0, psm_gap=-1083.0, psm_rel=-0.0087, psm_rel_lo=-0.0096, psm_lost_rel=0.020,
           psm_vs_reactive=17925.0, calls=0.34)          # from the October chat transcripts (abstract: $124,296 / $105,288)
FRESH_1400 = dict(psm_rel=-0.0128, psm_rel_lo=-0.0137, psm_rel_hi=-0.0119)   # rebuilt code, seeds 1400-1419 (fix1r_results.md)

out = "statistics/octrep.json"
fix1r_main("raw_results/octrep/or", out)
r = json.load(open(out)); m = r["means"]; d = r["psm_K3_vs_central"]
rel, lo, hi = d["profit_rel"]["mean"], d["profit_rel"]["lo"], d["profit_rel"]["hi"]
cmp = dict(
    central_profit=(m["final_qA"]["profit"], OCT["central"]), reactive_profit=(m["reactive"]["profit"], OCT["reactive"]),
    psm_profit_gap=(d["profit"]["mean"], OCT["psm_gap"]), psm_vs_reactive=(r["psm_K3_vs_reactive"]["profit"]["mean"], OCT["psm_vs_reactive"]),
    psm_calls=(m["psm_K3"]["calls"], OCT["calls"]), psm_lost_rel=(d["lost_rel"]["mean"], OCT["psm_lost_rel"]))
oct_inside = lo <= OCT["psm_rel"] <= hi
fresh_inside = lo <= FRESH_1400["psm_rel"] <= hi
if oct_inside and not fresh_inside: verdict = "REBUILT CODE REPRODUCES OCTOBER on its seeds -> the 99.1 vs 98.7 gap is the seed set"
elif fresh_inside and not oct_inside: verdict = "REBUILT CODE DOES NOT REPRODUCE OCTOBER -> the gap is an implementation difference"
elif oct_inside and fresh_inside: verdict = "INCONCLUSIVE: interval contains both values"
else: verdict = "NEITHER: result differs from both October and the 1400-1419 rebuild"
r["october_comparison"] = {k: dict(now=v[0], october=v[1]) for k, v in cmp.items()}
r["profit_kept_pct"] = 100 * (1 + rel); r["verdict"] = verdict
r["machine"] = open("raw_results/octrep/machine.txt").read().strip() if os.path.exists("raw_results/octrep/machine.txt") else None
json.dump(r, open(out, "w"), indent=1)
print("\n=== October replication (seeds 1300-1319) ===")
print("machine:", r["machine"])
for k, (now, octv) in cmp.items():
    print(f"  {k:16s} now {now:>12,.3f}   October {octv:>12,.3f}")
print(f"  price-guided keeps {100*(1+rel):.2f}% of central [{100*(1+lo):.2f}, {100*(1+hi):.2f}]   (October 99.13%; rebuild on 1400-1419: 98.72%)")
print("  pass bars (same as Fix 1):", r["bars"], "ALL PASS" if r["PASS"] else "NOT ALL PASS")
print("VERDICT:", verdict)
