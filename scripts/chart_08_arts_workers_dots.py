"""Chart 8 (dot plot): arts and design workers in the 25 largest commuting zones, 2020."""
from common import *

df = load()
us = national(df).loc[2020, "arts"]
top = df[df["year"] == 2020].nlargest(25, "pop").sort_values("arts")
rows = np.arange(len(top))

fig, ax = plt.subplots(figsize=(8.5, 8.5))
ax.hlines(rows, us, top["arts"], color=GRID, linewidth=2, zorder=1)
ax.scatter(top["arts"], rows, s=60, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
ax.axvline(us, color=MUTED, linewidth=1.5, linestyle=(0, (6, 4)), zorder=2)
ax.text(us + 0.2, -0.2, f"US average {us:.1f}", fontsize=9, color=MUTED, va="center")
ax.set_yticks(rows, top["name"], color=INK)
ax.set_ylim(-0.7, len(top) - 0.3)
ax.set_xlabel(LABELS["arts"])
ax.grid(axis="y", visible=False)
finish(fig, 8, "arts_workers_dots", "Arts and design work clusters in a few big zones",
       "Performing artists, visual artists and designers per 1,000 employed, 25 largest zones, 2020",
       "2020 is the 2016–20 American Community Survey.")
