"""Chart 13 (scatter plots): change in college share against change in amenity workers."""
from common import *

ch = changes(load(), 1980, 2020, ["college_share", "restaurants", "arts"], min_pop=100_000)

fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.6))
for ax, col, names, off in [
    (axes[0], "restaurants", ["Las Vegas", "San Francisco", "New York", "Boston"],
     {"Boston": (-2, -12), "San Francisco": (-4, -14), "New York": (-4, 10)}),
    (axes[1], "arts", ["Los Angeles", "New York", "San Francisco", "Boston", "Nashville", "Las Vegas", "Asheville"],
     {"Boston": (-4, -11), "San Francisco": (-6, 4), "Asheville": (-6, -3)}),
]:
    b, se = scatter_panel(ax, ch["college_share"], ch[col], ch["pop_0"])
    ax.axhline(0, color=MUTED, linewidth=1)
    label_points(ax, ch, "college_share", col, names, off)
    ax.set_title(f"Slope {b:+.2f} (SE {se:.2f})".replace("-", "−"))
    ax.set_xlabel("Change in college share (percentage points)")
    ax.set_ylabel({"restaurants": "Change in restaurant and bar workers per 1,000",
                   "arts": "Change in arts and design workers per 1,000"}[col])
finish(fig, 13, "changes_scatter", "Arts work grew more where college share grew more",
       f"Changes from 1980 to 2020, {len(ch)} zones with 100,000+ people in 1980. Lines are weighted by 1980 population.",
       "Slope: extra change in workers per 1,000 employed for each 1-point larger rise in college share.")
