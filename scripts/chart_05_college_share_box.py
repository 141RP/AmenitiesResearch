"""Chart 5 (box and whisker): spread of college share across commuting zones, by decade."""
from common import *

df = load().dropna(subset=["college_share"])
groups = [df.loc[df["year"] == y, "college_share"] for y in YEARS]

fig, ax = plt.subplots(figsize=(9, 5.6))
ax.boxplot(groups, positions=range(len(YEARS)), widths=0.45, patch_artist=True,
           boxprops={"facecolor": "#b6d5f8", "edgecolor": BLUE, "linewidth": 1.3},
           medianprops={"color": INK, "linewidth": 2},
           whiskerprops={"color": BLUE, "linewidth": 1.3}, capprops={"color": BLUE, "linewidth": 1.3},
           flierprops={"marker": "o", "markersize": 4, "markerfacecolor": BLUE,
                       "markeredgecolor": "white", "markeredgewidth": 0.4, "alpha": 0.6})
last = df[df["year"] == 2020].nlargest(1, "college_share").iloc[0]
ax.annotate(last["name"], (7, last["college_share"]), xytext=(-8, 0), textcoords="offset points",
            ha="right", va="center", fontsize=9)
ax.set_xticks(range(len(YEARS)), YEARS)
ax.set_ylabel(LABELS["college_share"])
ax.set_ylim(bottom=0)
ax.grid(axis="x", visible=False)
iqr = {y: g.quantile(0.75) - g.quantile(0.25) for y, g in zip(YEARS, groups)}
finish(fig, 5, "college_share_box", "The gap between educated and less educated zones widened",
       f"The middle half of zones spanned {iqr[1980]:.0f} points in 1980 and {iqr[2020]:.0f} points in 2020",
       "Box: middle half of zones. Line: median. Whiskers: up to 1.5 times the box height. Dots: zones beyond that.")
