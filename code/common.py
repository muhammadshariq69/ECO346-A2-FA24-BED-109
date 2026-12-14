"""Shared settings and data loaders. Registration no.: FA24-BED-109."""
import os, json
import numpy as np
import pandas as pd

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FOCUS = "BGR"
GROUP = ["BGR", "COG", "LKA", "NAM", "IDN", "PAK"]
NAMES = {"BGR": "Bulgaria", "COG": "Congo, Rep.", "LKA": "Sri Lanka",
         "NAM": "Namibia", "IDN": "Indonesia", "PAK": "Pakistan"}
COLORS = {"BGR": "#d62728", "COG": "#1f77b4", "LKA": "#2ca02c",
          "NAM": "#9467bd", "IDN": "#ff7f0e", "PAK": "#000000"}
IND = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet",
       "lfp_female", "fertility", "urban"]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
RES = os.path.join(ROOT, "results.json")


def save_result(key, value):
    d = json.load(open(RES)) if os.path.exists(RES) else {}
    d[key] = value
    json.dump(d, open(RES, "w"), indent=2, default=str)
    print(f"[result] {key}: {value}")


def load_cross_section():
    """Latest value in 2019-2024 per indicator; keep countries with all 8."""
    w = pd.read_csv(BASE + "wdi_multi.csv")
    if not set(IND) <= set(w.columns):  # long format -> pivot to wide
        ind_col = next(c for c in w.columns if w[c].astype(str).isin(IND).any())
        nums = [c for c in w.select_dtypes("number").columns if c != "year"]
        val_col = "value" if "value" in w.columns else nums[0]
        w = (w.pivot_table(index=["iso3", "year"], columns=ind_col, values=val_col)
               .reset_index())
    w = w[(w["year"] >= 2019) & (w["year"] <= 2024)]
    parts = []
    for c in IND:
        s = (w[["iso3", "year", c]].dropna().sort_values("year")
               .groupby("iso3")[c].last())
        parts.append(s)
    cs = pd.concat(parts, axis=1).dropna()
    print("Cross-section countries:", len(cs), "(expected 137)")
    return cs


def load_panel():
    """Maddison GDP pc, 1950-2022, balanced, minus RUS/SUN/CSK/YUG. Wide: year x country."""
    m = pd.read_csv(BASE + "mpd2023.csv")
    m = m[(m["year"] >= 1950) & (m["year"] <= 2022)][["countrycode", "year", "gdppc"]].dropna()
    n = m.groupby("countrycode")["year"].nunique()
    keep = n[n == 73].index.difference(["RUS", "SUN", "CSK", "YUG"])
    p = m[m["countrycode"].isin(keep)].pivot(index="year", columns="countrycode", values="gdppc")
    print("Panel countries:", p.shape[1], "(expected 141)")
    return p
