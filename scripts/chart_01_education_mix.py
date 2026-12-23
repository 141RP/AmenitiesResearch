"""Chart 1 (stacked bar): education mix of the US labor force, by decade."""
from common import *

us = national(load())
cols = ["pums_lf_2564_college", "pums_lf_2564_somecoll", "pums_lf_2564_hs", "pums_lf_2564_lths"]
names = ["College degree", "Some college", "High school", "Less than high school"]
# Shares of workers with a reported education (2.3% are unreported in 1950, none later)
share = 100 * us[cols].div(us[cols].sum(axis=1), axis=0)

fig, ax = plt.subplots(figsize=(9, 5.6))
base = np.zeros(len(share))
for col, name, color in zip(cols, names, BLUES[::-1]):
    ax.bar(range(len(share)), share[col], bottom=base, width=0.62, color=color,
           edgecolor="white", linewidth=2, label=name)
    if col == cols[0]:
        for i, v in enumerate(share[col]):
            ax.text(i, v / 2, f"{v:.0f}%", ha="center", va="center", color="white", fontsize=9)
    base += share[col].to_numpy()
ax.set_xticks(range(len(share)), share.index)
ax.set_ylabel("Share of labor force aged 25–64 (%)")
ax.set_ylim(0, 100)
ax.grid(axis="x", visible=False)
handles, labels = ax.get_legend_handles_labels()
ax.legend(handles[::-1], labels[::-1], loc="center left", bbox_to_anchor=(1.0, 0.5))
finish(fig, 1, "education_mix", "The US labor force became far more educated",
       "Education of people aged 25–64 in the labor force, all commuting zones combined",
       "College degree means 4+ years of college through 1980 and a bachelor's degree or more from 1990.")
