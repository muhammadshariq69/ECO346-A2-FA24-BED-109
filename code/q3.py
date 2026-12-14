"""Question 3: one country, four views (focus country BGR)."""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from statsmodels.tsa.filters.hp_filter import hpfilter
from common import *

BASE_YEAR = 1950   # <-- CHOOSE YOUR OWN base year and justify it in the README

p = load_panel()
y = p[FOCUS]
ly = np.log(y)
idx = 100 * y / y.loc[BASE_YEAR]
ma = ly.rolling(5, center=True).mean()
_, trend = hpfilter(ly, lamb=100)

growth = 100 * (ly.loc[2022] - ly.loc[1950]) / 72
save_result("Q3_base_year", BASE_YEAR)
save_result("Q3_avg_annual_growth_pct", round(growth, 2))
tail = pd.DataFrame({"log_gdppc": ly, "MA5": ma, "HP100": trend}).loc[2018:2022]
print(tail.round(4))
save_result("Q3_tail_2018_2022", tail.round(4).to_dict(orient="index"))

fig, axs = plt.subplots(2, 2, figsize=(11, 8))
c = COLORS[FOCUS]
axs[0, 0].plot(y.index, y, color=c); axs[0, 0].set_title("(a) Level, linear axis")
axs[0, 1].plot(y.index, y, color=c); axs[0, 1].set_yscale("log"); axs[0, 1].set_title("(b) Level, log axis")
axs[1, 0].plot(idx.index, idx, color=c); axs[1, 0].axhline(100, color="grey", lw=0.8)
axs[1, 0].set_title(f"(c) Index, {BASE_YEAR} = 100")
axs[1, 1].plot(ly.index, ly, color="grey", lw=1, label="log GDPpc")
axs[1, 1].plot(ma.index, ma, color="tab:blue", lw=2, label="Centered 5-yr MA")
axs[1, 1].plot(trend.index, trend, color=c, lw=2, label="HP trend (λ=100)")
axs[1, 1].legend(frameon=False); axs[1, 1].set_title("(d) Log GDPpc, MA and HP trend")
for a in axs.ravel():
    a.set_xlabel("Year")
    for s in ["top", "right"]: a.spines[s].set_visible(False)
fig.suptitle(f"Figure 3. GDP per capita, {NAMES[FOCUS]}, 1950-2022 (Maddison 2023)")
fig.tight_layout(); fig.savefig(f"{FIG}/fig3_four_views.svg"); plt.close(fig)
