"""Chart 6 (box and whisker): amenity workers by how college-educated the zone is, 1980 and 2020."""
from common import *

df = load()
df = df[(df["pop"] >= 100_000) & df["year"].isin([1980, 2020])].dropna(subset=["college_share"])
# Quartiles are set separately in each year
df["quartile"] = df.groupby("year")["college_share"].transform(lambda s: pd.qcut(s, 4, labels=False))

fig, axes = plt.subplots(1, 2, figsize=(11, 5.6))
for ax, col, name in [(axes[0], "restaurants", "Restaurants and bars"), (axes[1], "arts", "Arts and design")]:
    for year, shift, color in [(1980, -0.19, BLUE), (2020, 0.19, ORANGE)]:
        groups = [df.loc[(df["year"] == year) & (df["quartile"] == q), col] for q in range(4)]
        ax.boxplot(groups, positions=np.arange(4) + shift, widths=0.3, patch_artist=True,
                   boxprops={"facecolor": color, "edgecolor": color, "alpha": 0.55},
                   medianprops={"color": INK, "linewidth": 2},
                   whiskerprops={"color": color}, capprops={"color": color},
                   flierprops={"marker": "o", "markersize": 4, "markerfacecolor": color,
                               "markeredgecolor": "white", "markeredgewidth": 0.4, "alpha": 0.7})
    ax.set_xticks(range(4), ["Least\neducated", "2nd", "3rd", "Most\neducated"])
    ax.set_xlabel("Quarter of zones by college share")
    ax.set_title(name)
    ax.set_ylim(0, {"restaurants": 125, "arts": 27}[col])
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Workers per 1,000 employed")
for color, year in [(BLUE, 1980), (ORANGE, 2020)]:
    axes[0].bar([0], [0], color=color, alpha=0.55, label=str(year))
axes[0].legend(loc="upper left", ncols=2)
finish(fig, 6, "amenities_by_college_quartile_box", "Educated zones have more arts and design workers",
       "Workers per 1,000 employed, zones grouped by college share within each year (100,000+ people that year)",
       "Box: middle half of zones. Line: median. Whiskers: up to 1.5 times the box height. Dots: zones beyond that.")
