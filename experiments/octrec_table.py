import glob, sys, pandas as pd
R="raw_results/"
def load(pat):
    fs=[f for f in glob.glob(pat) if not f.endswith("_meta.csv") and "_tmp" not in f]
    E=pd.concat([pd.read_csv(f) for f in fs]); M=pd.concat([pd.read_csv(f.replace(".csv","_meta.csv")) for f in fs])
    return E.groupby(["scenario","seed","policy"]).profit.sum().reset_index().merge(M[["scenario","seed","policy","q_abandoned","syncs"]])
c=load(R+"fix1r/dev_*.csv"); c=c[c.policy=="final_qA"]; e=load(R+"octrec/*.csv")
cp,cl=c.profit.mean(),c.q_abandoned.mean()
g=e.groupby("policy").agg(profit=("profit","mean"),lost=("q_abandoned","mean"),calls=("syncs","mean"),n=("seed","size"))
g["profit_%"]=(100*g.profit/cp).round(2); g["lost_%"]=(100*(g.lost/cl-1)).round(1); g["calls"]=(g.calls/50).round(2)
print(g[["n","calls","profit_%","lost_%"]].to_string())
print("October dev fingerprint: K3 99.07/+2.1, K5 98.7/+4.2, K10 98.8/+8.0, norider_K5 94.0/+45")
