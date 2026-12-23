"""Chart 14 (scatter plots): did zones that were already educated in 1980 pull ahead?"""
from common import *

ch = changes(load(), 1980, 2020, ["college_share", "arts"], min_pop=100_000)

fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.6))
for ax, col, names, off, ylab in [
    (axes[0], "college_share", ["San Francisco", "Washington DC", "New York", "Boston", "Las Vegas"],
     {"Washington DC": (-6, -12), "San Francisco": (6, -8)},
     "Change in college share, 1980–2020 (points)"),
    (axes[1], "arts", ["San Francisco", "Los Angeles", "New York", "Washington DC", "Las Vegas"],
     {"Washington DC": (-4, -11), "San Francisco": (-6, -10)},
     "Change in arts and design workers per 1,000"),
]:
    b, se = scatter_panel(ax, ch["college_share_0"], ch[col], ch["pop_0"])
    ax.axhline(0, color=MUTED, linewidth=1)
    label_points(ax, ch, "college_share_0", col, names, off)
    ax.set_title(f"Slope {b:+.2f} (SE {se:.2f})".replace("-", "−"))
    ax.set_xlabel("College share in 1980 (%)")
    ax.set_ylabel(ylab)
finish(fig, 14, "starting_point_scatter", "Zones that started out educated pulled further ahead",
       f"1980 college share against later change, {len(ch)} zones with 100,000+ people in 1980, weighted by 1980 population",
       "Slope: extra change by 2020 for each 1-point higher college share in 1980.")
