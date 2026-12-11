"""Cumulative lost riders over time, Brooklyn sudden surge, seed 1400 (one recorded episode).
Source: demo/data/brooklyn.json (recorded by demo/precompute.py with frozen settings).

    python slides/make_surge_chart.py demo/data/brooklyn.json slides/figures/surge_lost_riders_seed1400.png
"""
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
pol = d["regimes"]["surge"]["policies"]
series = [("reactive", "Reactive rule", "#8C8C8C", (0, (4, 3)), 2.0),
          ("q_cusum_smpc", "Strong baseline (look-ahead, no queue)", "#3A3A3A", "solid", 2.0),
          ("final_qA", "Ours (queue-aware)", "#B8833A", "solid", 3.0)]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15})
fig, ax = plt.subplots(figsize=(13.33, 5.6), dpi=200)
bg = "#F2F2F2"; fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
ends = []
for key, label, col, ls, lw in series:
    st = pol[key]["steps"]
    t = [0] + [x["minute"] + d["step_min"] for x in st]
    y = [0] + [x["cum_abandoned"] for x in st]
    ax.plot(t, y, color=col, ls=ls, lw=lw, solid_capstyle="round")
    ends.append((y[-1], label, col, t[-1]))
    assert abs(y[-1] - pol[key]["done"]["abandoned"]) < 0.01
for yv, label, col, tx in ends:
    ax.text(tx + 2, yv, f"{label}  {yv:,.0f}", color="#222222", va="center", fontsize=13)
    ax.plot([tx], [yv], "o", color=col, ms=6)
ax.axvline(45, color="#B0B0B0", lw=1)
ax.text(46, ax.get_ylim()[1] * 0.97, "minute 45: demand in two zones jumps to 3×", color="#555555", fontsize=12, va="top")
ax.set_xlim(0, 150 + 95)
ax.set_xticks(range(0, 151, 30))
ax.set_xlabel("Minutes into the episode", color="#555555")
ax.set_ylabel("Riders lost (cumulative)", color="#555555")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
for s in ["left", "bottom"]: ax.spines[s].set_color("#BBBBBB")
ax.tick_params(colors="#555555")
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.grid(False)
for yv in ax.get_yticks()[1:-1]: ax.plot([0,150],[yv,yv],color="#DDDDDD",lw=0.8,zorder=0); ax.set_axisbelow(True)
ax.spines["bottom"].set_bounds(0, 150)
fig.tight_layout()
fig.savefig(out, facecolor=bg)
print("saved", out, [(round(e[0]), e[1]) for e in ends])
