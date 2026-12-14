"""Question 1: three indices and slopegraph."""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import *

cs = load_cross_section()

def score(x, lo, hi):
    return ((x - lo) / (hi - lo)).clip(0, 1)

S = pd.DataFrame(index=cs.index)
S["gdppc_ppp"] = score(np.log(cs["gdppc_ppp"]), np.log(100), np.log(75000))
S["life_exp"] = score(cs["life_exp"], 20, 85)
S["u5mr"] = score(cs["u5mr"], 200, 0)          # reversed
S["ter_gross"] = score(cs["ter_gross"], 0, 100)
S["internet"] = score(cs["internet"], 0, 100)
S["lfp_female"] = score(cs["lfp_female"], 0, 100)
S.to_csv(f"{ROOT}/scores.csv")

five = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet"]
I = pd.DataFrame(index=cs.index)
I["I1"] = S[five].mean(axis=1)
I["I2"] = np.exp(np.log(S[five].where(S[five] > 0, 0)).replace(-np.inf, -np.inf).mean(axis=1)) \
    if False else S[five].prod(axis=1) ** (1 / 5)
I["I3"] = S.mean(axis=1)
R = I.rank(ascending=False, method="min").astype(int)
R.to_csv(f"{ROOT}/ranks.csv")

print(R.loc[GROUP])
save_result("Q1_focus_ranks_BGR", {k: int(R.loc[FOCUS, k]) for k in ["I1", "I2", "I3"]})
save_result("Q1_group_ranks", R.loc[GROUP].to_dict(orient="index"))
d12 = (R.loc[GROUP, "I2"] - R.loc[GROUP, "I1"]).abs().mean()
d13 = (R.loc[GROUP, "I3"] - R.loc[GROUP, "I1"]).abs().mean()
save_result("Q1_mean_abs_rank_change_I1_to_I2", round(d12, 2))
save_result("Q1_mean_abs_rank_change_I1_to_I3", round(d13, 2))

def spread(vals, gap):
    """Push label positions apart so they do not overlap."""
    order = np.argsort(vals); pos = np.array(vals, float)[order]
    for _ in range(200):
        for i in range(1, len(pos)):
            if pos[i] - pos[i - 1] < gap:
                m = (pos[i] + pos[i - 1]) / 2
                pos[i - 1], pos[i] = m - gap / 2, m + gap / 2
    out = np.empty_like(pos); out[order] = pos
    return out

fig, ax = plt.subplots(figsize=(8, 7))
xs = [0, 1, 2]
cols = ["I1", "I2", "I3"]
for j, x in enumerate(xs):
    vals = [R.loc[c, cols[j]] for c in GROUP]
    adj = spread(vals, 5)
    for c, v, a in zip(GROUP, vals, adj):
        side = -1 if j == 0 else 1
        if j == 1:
            continue
        ax.text(x + 0.04 * side, a, f"{NAMES[c]} ({v})", ha="right" if side < 0 else "left",
                va="center", fontsize=9, color=COLORS[c])
for c in GROUP:
    ax.plot(xs, [R.loc[c, k] for k in cols], "-o", color=COLORS[c],
            lw=3 if c == FOCUS else 1.8, ms=5)
    ax.text(1, R.loc[c, "I2"] - 2, str(R.loc[c, "I2"]), ha="center", fontsize=8, color=COLORS[c])
ax.set_xticks(xs)
ax.set_xticklabels(["I1: arithmetic\n(5 indicators)", "I2: geometric\n(5 indicators)",
                    "I3: arithmetic\n(6 indicators)"])
ax.set_xlim(-0.8, 2.8); ax.invert_yaxis()
ax.set_ylabel("World rank (1 = highest, of %d)" % len(R))
ax.set_title("Figure 1. World ranks of six countries under three indices")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{FIG}/fig1_slopegraph.svg"); plt.close(fig)
