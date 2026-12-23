"""Chart 15 (bubble plot): college share, college wage premium, population and arts work, 2020."""
from matplotlib.colors import LinearSegmentedColormap

from common import *

df = load()
df = df[df["year"] == 2020].nlargest(100, "pop")  # biggest first, so small bubbles land on top
ramp = LinearSegmentedColormap.from_list("b", ["#cce3fd", "#338ced", "#0e3d7e"])
size = lambda pop: pop / 1e6 * 70

fig, ax = plt.subplots(figsize=(10.5, 7))
dots = ax.scatter(df["college_share"], df["wage_premium"], s=size(df["pop"]), c=df["arts"], cmap=ramp,
                  edgecolor="white", linewidth=1.2, alpha=0.92)
label_points(ax, df, "college_share", "wage_premium",
             ["New York", "Los Angeles", "Chicago", "San Francisco", "San Jose", "Washington DC",
              "Las Vegas", "McAllen", "Houston", "Bridgeport"],
             {"New York": (-15, 10), "Los Angeles": (-18, 0), "Chicago": (-2, -20), "San Francisco": (-2, 14),
              "Washington DC": (-2, 14), "Bridgeport": (-10, 5), "Houston": (-10, 6), "Las Vegas": (-8, 2)})
bar = fig.colorbar(dots, ax=ax, shrink=0.6)
bar.outline.set_visible(False)
bar.set_label("Arts and design workers per 1,000 employed", color=MUTED)
for pop in (1, 5, 15):
    ax.scatter([], [], s=size(pop * 1e6), color=NEUTRAL, label=f"{pop} million")
ax.legend(title="Population", loc="upper left", labelspacing=1.8, borderpad=1.2, handletextpad=1.6)
ax.set_xlabel(LABELS["college_share"])
ax.set_ylabel("College wage premium (%)")
finish(fig, 15, "wage_premium_bubble", "Large, educated zones pay graduates a bigger premium",
       "100 largest commuting zones, 2020. Bubble size is population; darker means more arts and design work.",
       "Wage premium: how much more the average college graduate earns than the average non-graduate, employed people 25–64.")
