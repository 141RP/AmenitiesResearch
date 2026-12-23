"""Chart 2 (bar charts): amenity workers per 1,000 employed, by decade."""
from common import *

us = national(load())
panels = [("restaurants", "Restaurants and bars", False), ("perf_arts", "Performing arts", True),
          ("art_design", "Visual artists and designers", False), ("recreation", "Recreation", False)]

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
for ax, (col, name, has_break) in zip(axes.flat, panels):
    # Gray bars: musicians were counted together with music teachers in 1950 and 1960
    colors = [NEUTRAL if has_break and y < 1970 else BLUE for y in us.index]
    ax.bar(range(len(us)), us[col], width=0.6, color=colors)
    for i in (0, len(us) - 1):
        ax.text(i, us[col].iloc[i], f"{us[col].iloc[i]:.1f}", ha="center", va="bottom", fontsize=9)
    if has_break:
        ax.text(2.0, us[col].max() * 1.04, "Gray: includes music teachers", fontsize=8.5, color=MUTED, va="bottom")
        ax.set_ylim(0, us[col].max() * 1.2)
    ax.set_xticks(range(len(us)), us.index)
    ax.set_title(name)
    ax.grid(axis="x", visible=False)
for ax in axes[:, 0]:
    ax.set_ylabel("Workers per 1,000 employed")
finish(fig, 2, "amenity_workers_by_decade", "Amenity work takes up more of US jobs than in 1970",
       "US workers per 1,000 employed people aged 16+. Each panel has its own scale.",
       "Restaurants and bars are counted by industry (IND1950); the others by occupation (OCC2010).\n"
       "Part of the 1990–2000 jump in recreation probably comes from new occupation codes in the 2000 census.")
