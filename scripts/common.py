"""Shared code for every chart: loads the panel, builds the measures, sets the look.

Change a definition or a color here and every chart picks it up the next time it runs.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
YEARS = [1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020]

# Colors (colorblind-checked in this order; use at most three together)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
BLUES = ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]  # light to dark, for ordered groups
INK, MUTED, GRID, NEUTRAL = "#191919", "#666666", "#e4e4e4", "#b8b8b8"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "axes.titlesize": 11,
    "axes.titleweight": "semibold", "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.major.size": 0, "ytick.major.size": 0,
    "legend.frameon": False, "figure.facecolor": "white", "savefig.dpi": 160,
})

# Measures used across charts: column -> axis label
LABELS = {
    "college_share": "College share of labor force (%)",
    "restaurants": "Restaurant and bar workers per 1,000 employed",
    "perf_arts": "Performing arts workers per 1,000 employed",
    "art_design": "Visual artists and designers per 1,000 employed",
    "arts": "Arts and design workers per 1,000 employed",
    "recreation": "Recreation workers per 1,000 employed",
    "wage_premium": "College wage premium (%)",
    "lf_rate": "Labor force share of population (%)",
    "log_pop": "Population (log)",
}


def add_measures(df):
    """Add rates to a table holding the panel's count columns (zone-years or national sums)."""
    df = df.copy()
    per_1000 = lambda col: 1000 * df[col] / df["pums_emp16"]
    df["college_share"] = 100 * df["pums_lf_2564_college"] / df["pums_lf_2564"]
    df["restaurants"] = per_1000("pums_ind50_restaurants")
    df["perf_arts"] = per_1000("pums_occ10_perf_arts")
    df["art_design"] = per_1000("pums_occ10_visual_arts") + per_1000("pums_occ10_designers")
    df["arts"] = df["perf_arts"] + df["art_design"]
    df["recreation"] = per_1000("pums_occ10_recreation")
    df["lf_rate"] = 100 * df["pums_lf16"] / df["pums_pop"]
    df["log_pop"] = np.log(df["pop"])
    df["wage_premium"] = 100 * (df["pums_wage_college_mean"] / df["pums_wage_noncollege_mean"] - 1)
    return df


def load():
    """One row per commuting zone and year, with zone names and measures."""
    panel = pd.read_csv(DATA / "cz_panel_main.csv")
    names = pd.read_csv(DATA / "cz_names.csv")[["czone", "name"]]
    return add_measures(panel.merge(names, on="czone", how="left", validate="many_to_one"))


def national(df):
    """US totals by year, turned into the same measures. Wages are weighted by earners."""
    parts = df.assign(
        _c=df["pums_wage_college_mean"] * df["pums_wage_college_n"],
        _n=df["pums_wage_noncollege_mean"] * df["pums_wage_noncollege_n"],
    )
    us = parts.groupby("year").sum(numeric_only=True)
    us["pums_wage_college_mean"] = us["_c"] / us["pums_wage_college_n"]
    us["pums_wage_noncollege_mean"] = us["_n"] / us["pums_wage_noncollege_n"]
    return add_measures(us)


def changes(df, start, end, cols, min_pop=0):
    """Change in each measure from start to end, for zones with min_pop people in the start year.

    Columns: the change under its own name, the starting level as <col>_0, and pop_0 / pop_1.
    """
    a = df[df["year"] == start].set_index("czone")
    b = df[df["year"] == end].set_index("czone")
    a = a[a["pop"] >= min_pop]
    b = b.reindex(a.index)
    out = pd.DataFrame({"name": a["name"], "pop_0": a["pop"], "pop_1": b["pop"]})
    for c in cols:
        out[c] = b[c] - a[c]
        out[c + "_0"] = a[c]
    return out.dropna()


def weighted_fit(x, y, w):
    """Weighted least squares of y on x. Returns slope, robust (HC1) standard error, intercept."""
    x, y, w = (np.asarray(v, float) for v in (x, y, w))
    X = np.column_stack([np.ones_like(x), x])
    bread = np.linalg.inv(X.T @ (w[:, None] * X))
    beta = bread @ (X.T @ (w * y))
    resid = y - X @ beta
    meat = X.T @ ((w * resid)[:, None] ** 2 * X)
    cov = bread @ meat @ bread * len(x) / (len(x) - 2)
    return beta[1], np.sqrt(cov[1, 1]), beta[0]


def weighted_corr(df, w):
    """Weighted Pearson correlation matrix."""
    w = np.asarray(w, float) / np.sum(w)
    z = df - (df.mul(w, axis=0)).sum()
    cov = z.T @ z.mul(w, axis=0)
    sd = np.sqrt(np.diag(cov))
    return cov / np.outer(sd, sd)


def scatter_panel(ax, x, y, w, color=BLUE, fit=True):
    """Dots plus a population-weighted fit line; returns the slope and its standard error."""
    ax.scatter(x, y, s=26, color=color, alpha=0.55, linewidth=0.5, edgecolor="white")
    b, se, a = weighted_fit(x, y, w)
    if fit:
        xs = np.array([x.min(), x.max()])
        ax.plot(xs, a + b * xs, color=INK, linewidth=2)
    return b, se


def label_points(ax, df, x, y, names, offsets=None):
    """Write zone names next to their dots. offsets: name -> (dx, dy) in points."""
    offsets = offsets or {}
    for _, r in df[df["name"].isin(names)].iterrows():
        dx, dy = offsets.get(r["name"], (6, 4))
        ax.annotate(r["name"], (r[x], r[y]), xytext=(dx, dy), textcoords="offset points",
                    fontsize=8.5, color=INK, ha="right" if dx < 0 else "left",
                    bbox={"facecolor": "white", "alpha": 0.7, "edgecolor": "none", "pad": 0.5})


def finish(fig, number, slug, title, subtitle, note="", top=None):
    """Add title, subtitle and source line, then save figures/NN_slug.png."""
    h = fig.get_size_inches()[1]
    top = top if top is not None else 1 - 0.95 / h
    bottom = (0.3 + 0.17 * (note.count("\n") + 1 if note else 0) + 0.12) / h
    fig.tight_layout(rect=(0.01, bottom, 0.99, top))
    fig.text(0.02, 1 - 0.18 / h, f"Chart {number}. {title}", fontsize=14, fontweight="bold", va="top")
    fig.text(0.02, 1 - 0.50 / h, subtitle, fontsize=10, color=MUTED, va="top")
    foot = (note + "\n" if note else "") + "Source: IPUMS USA and NHGIS, 1990 commuting zones (data/cz_panel_main.csv)."
    fig.text(0.02, 0.1 / h, foot, fontsize=8, color=MUTED, va="bottom", linespacing=1.35)
    FIGURES.mkdir(exist_ok=True)
    path = FIGURES / f"{number:02d}_{slug}.png"
    fig.savefig(path)
    plt.close(fig)
    print("saved", path.relative_to(ROOT))
