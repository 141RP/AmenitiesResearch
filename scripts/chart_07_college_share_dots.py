"""Chart 7 (dot plot): college share in 1980 and 2020 for the 25 largest commuting zones."""
from common import *

df = load()
top = df[df["year"] == 2020].nlargest(25, "pop").sort_values("college_share")
then = df[df["year"] == 1980].set_index("czone")["college_share"].reindex(top["czone"]).to_numpy()
now = top["college_share"].to_numpy()
rows = np.arange(len(top))

fig, ax = plt.subplots(figsize=(8.5, 8.5))
ax.hlines(rows, then, now, color=NEUTRAL, linewidth=2, zorder=1)
ax.scatter(then, rows, s=60, color=BLUE, edgecolor="white", linewidth=1.5, label="1980", zorder=2)
ax.scatter(now, rows, s=60, color=ORANGE, edgecolor="white", linewidth=1.5, label="2020", zorder=2)
ax.set_yticks(rows, top["name"], color=INK)
ax.set_ylim(-0.7, len(top) - 0.3)
ax.set_xlabel(LABELS["college_share"])
ax.grid(axis="y", visible=False)
ax.legend(loc="lower right")
finish(fig, 7, "college_share_dots", "College share in the 25 largest zones, 1980 and 2020",
       "Share of the labor force aged 25–64 with a college degree, sorted by 2020")
