"""Question 4: trajectories, event time, sigma convergence."""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import *

p = load_panel()
lp = np.log(p)

# ---- 4a
fig, ax = plt.subplots(figsize=(9, 7))
for c in p.columns:
    if c not in GROUP:
        ax.plot(p.index, p[c], color="lightgrey", lw=0.6)
ends = {c: p[c].iloc[-1] for c in GROUP}
ypos = dict(zip(sorted(ends, key=ends.get), [0] * 6))
srt = sorted(GROUP, key=lambda c: ends[c])
lab = np.log(np.array([ends[c] for c in srt]))
for i in range(1, len(lab)):          # simple de-overlap in log space
    lab[i] = max(lab[i], lab[i - 1] + 0.12)
for c, l in zip(srt, lab):
    ax.plot(p.index, p[c], color=COLORS[c], lw=2.5 if c == FOCUS else 1.8)
    ax.text(2023, np.exp(l), NAMES[c], color=COLORS[c], va="center", fontsize=9)
ax.set_yscale("log"); ax.set_xlim(1950, 2036)
ax.set_ylabel("GDP per capita (log axis)"); ax.set_xlabel("Year")
ax.set_title("Figure 4a. 141 countries, 1950-2022; your six highlighted")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig4a_spaghetti.svg"); plt.close(fig)

# ---- 4b
dbl = {}
fig, ax = plt.subplots(figsize=(9, 6))
for c in GROUP:
    s = p[c]
    hit = s[s >= 2 * s.loc[1950]]
    if hit.empty:
        dbl[c] = None; print(c, "never doubles"); continue
    d = int(hit.index[0]); dbl[c] = d
    w = s.loc[max(d - 10, 1950):min(d + 25, 2022)]
    ax.plot(w.index - d, 100 * w / s.loc[d], color=COLORS[c],
            lw=2.5 if c == FOCUS else 1.8, label=f"{NAMES[c]} (t=0: {d})")
ax.axvline(0, color="grey", lw=0.8); ax.axhline(100, color="grey", lw=0.8)
ax.set_xlabel("Years from doubling year (t = 0)"); ax.set_ylabel("GDP per capita index (t=0 = 100)")
ax.legend(frameon=False); ax.set_title("Figure 4b. Event time around the doubling year")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig4b_event_time.svg"); plt.close(fig)
save_result("Q4_doubling_years", {NAMES[c]: dbl[c] for c in GROUP})
save_result("Q4_doubling_year_focus_BGR", dbl[FOCUS])

# ---- 4c  (sample sd, ddof=1, as in pandas/R/Stata)
sd6 = lp[GROUP].std(axis=1, ddof=1)
sdall = lp.std(axis=1, ddof=1)
save_result("Q4_sd6_1950_2022", [round(sd6.loc[1950], 2), round(sd6.loc[2022], 2)])
save_result("Q4_sdall_1950_2022", [round(sdall.loc[1950], 2), round(sdall.loc[2022], 2)])
save_result("Q4_sd6_1950_2022_ddof0_for_reference",
            [round(lp[GROUP].std(axis=1, ddof=0).loc[1950], 2), round(lp[GROUP].std(axis=1, ddof=0).loc[2022], 2)])
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(sd6.index, sd6, color=COLORS[FOCUS], lw=2.5, label="Your six countries")
ax.plot(sdall.index, sdall, color="grey", lw=2, label="All 141 countries")
ax.set_xlabel("Year"); ax.set_ylabel("Std. dev. of log GDP per capita")
ax.legend(frameon=False); ax.set_title("Figure 4c. Sigma convergence")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig4c_sigma.svg"); plt.close(fig)
