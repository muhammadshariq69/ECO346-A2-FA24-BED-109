"""Question 2: Spearman heatmap and country profiles."""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform
from common import *

cs = load_cross_section()
X = cs.copy()
X["gdppc_ppp"] = np.log(X["gdppc_ppp"])
X = X.rename(columns={"gdppc_ppp": "log_gdppc_ppp"})
rho = X.corr(method="spearman")

# reorder by hierarchical clustering on 1 - rho
dist = 1 - rho.values
np.fill_diagonal(dist, 0)
order = leaves_list(linkage(squareform(dist, checks=False), "average"))
rho_o = rho.iloc[order, order]
rho_o.round(3).to_csv(f"{ROOT}/spearman_matrix.csv")

# least correlated indicator = lowest mean |rho| with the other seven
mabs = (rho.abs().sum() - 1) / (len(rho) - 1)
print(mabs.sort_values())
save_result("Q2_mean_abs_spearman", mabs.round(3).sort_values().to_dict())
save_result("Q2_least_correlated_indicator", mabs.idxmin())

fig, ax = plt.subplots(figsize=(7.5, 6.5))
im = ax.imshow(rho_o.values, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(rho_o))); ax.set_yticks(range(len(rho_o)))
ax.set_xticklabels(rho_o.columns, rotation=45, ha="right"); ax.set_yticklabels(rho_o.index)
for i in range(len(rho_o)):
    for j in range(len(rho_o)):
        v = rho_o.values[i, j]
        ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8,
                color="white" if abs(v) > 0.6 else "black")
fig.colorbar(im, ax=ax, label="Spearman rho")
ax.set_title("Figure 2a. Rank correlations, 137 countries (clustered order)")
fig.tight_layout(); fig.savefig(f"{FIG}/fig2a_heatmap.svg"); plt.close(fig)

# Figure 2b: small multiples of the six goalpost scores
S = pd.read_csv(f"{ROOT}/scores.csv", index_col=0)
labels = ["GDPpc\n(log)", "Life\nexp.", "U5MR\n(rev.)", "Tertiary", "Internet", "Women\nLFP"]
fig, axes = plt.subplots(2, 3, figsize=(10, 6), sharey=True)
for ax, c in zip(axes.ravel(), GROUP):
    v = S.loc[c].values
    ax.bar(range(6), v, color=COLORS[c] if c != "PAK" else "#555555")
    ax.plot(range(6), S.median().values, "k_", ms=14, mew=2)  # world median marker
    ax.set_title(NAMES[c], fontsize=11); ax.set_ylim(0, 1)
    ax.set_xticks(range(6)); ax.set_xticklabels(labels, fontsize=7)
fig.suptitle("Figure 2b. Goalpost scores (bars) vs world median (black ticks)")
fig.tight_layout(); fig.savefig(f"{FIG}/fig2b_profiles.svg"); plt.close(fig)
print(S.loc[GROUP].round(2))
