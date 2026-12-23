"""Chart 4 (histograms): change in amenity workers per 1,000 employed, 1980-2020."""
from common import *

ch = changes(load(), 1980, 2020, ["restaurants", "arts"], min_pop=100_000)

fig, axes = plt.subplots(1, 2, figsize=(10.5, 5), sharey=True)
for ax, col, step, name in [(axes[0], "restaurants", 5, "Restaurants and bars"),
                            (axes[1], "arts", 1, "Arts and design")]:
    v = ch[col]
    bins = np.arange(np.floor(v.min() / step) * step, v.max() + step, step)
    ax.hist(v, bins=bins, color=BLUE, edgecolor="white", linewidth=1)
    ax.axvline(0, color=MUTED, linewidth=1)
    ax.axvline(v.median(), color=INK, linewidth=1.5, linestyle=(0, (4, 3)))
    ax.set_ylim(0, 100)
    ax.text(v.median(), 97, f"  Median {v.median():+.1f}", fontsize=9, va="top")
    ax.set_title(f"{name}: rose in {100 * (v > 0).mean():.0f}% of zones")
    ax.set_xlabel("Change in workers per 1,000 employed")
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Commuting zones")
finish(fig, 4, "amenity_change_histograms", "Amenity work grew as a share of jobs in most zones",
       f"Change from 1980 to 2020, {len(ch)} commuting zones with at least 100,000 people in 1980")
