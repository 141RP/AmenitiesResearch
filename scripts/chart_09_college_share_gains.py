"""Chart 9 (bar chart): biggest and smallest gains in college share, 100 largest zones."""
from common import *

ch = changes(load(), 1980, 2020, ["college_share"])
ch = ch.nlargest(100, "pop_1").sort_values("college_share")
pick = pd.concat([ch.head(10), ch.tail(10)])
rows = np.r_[0:10, 11:21]
median = ch["college_share"].median()

fig, ax = plt.subplots(figsize=(8.5, 7.5))
ax.barh(rows, pick["college_share"], height=0.62, color=[NEUTRAL] * 10 + [BLUE] * 10)
for r, v in zip(rows, pick["college_share"]):
    ax.text(v + 0.25, r, f"{v:.1f}", va="center", fontsize=9)
ax.axvline(median, color=MUTED, linewidth=1.5, linestyle=(0, (6, 4)))
ax.text(median + 0.25, 10, f"Median of the 100 zones: {median:.1f}", fontsize=9, color=MUTED, va="center")
ax.set_yticks(rows, pick["name"], color=INK)
ax.set_xlabel("Change in college share of labor force, 1980–2020 (percentage points)")
ax.grid(axis="y", visible=False)
finish(fig, 9, "college_share_gains", "Where college share grew most and least",
       "Top 10 and bottom 10 among the 100 largest commuting zones by 2020 population")
