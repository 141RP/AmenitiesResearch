"""Chart 3 (histograms): how college share is spread across commuting zones, each decade."""
from common import *

df = load().dropna(subset=["college_share"])
bins = np.arange(0, 60, 2.5)

fig, axes = plt.subplots(2, 4, figsize=(12, 6), sharex=True, sharey=True)
for ax, year in zip(axes.flat, YEARS):
    s = df.loc[df["year"] == year, "college_share"]
    ax.hist(s, bins=bins, color=BLUE, edgecolor="white", linewidth=1)
    ax.axvline(s.median(), color=INK, linewidth=1.5, linestyle=(0, (4, 3)))
    ax.text(s.median() + 1.5, 0.95, f"Median {s.median():.0f}%", transform=ax.get_xaxis_transform(),
            fontsize=9, va="top")
    ax.set_title(year)
    ax.grid(axis="x", visible=False)
for ax in axes[:, 0]:
    ax.set_ylabel("Commuting zones")
for ax in axes[1]:
    ax.set_xlabel("College share (%)")
finish(fig, 3, "college_share_histograms", "College share rose everywhere, and zones spread apart",
       "Number of commuting zones by college share of the labor force aged 25–64. Every zone counts once.",
       "1950 and 1970 come from smaller samples, so small zones are noisier in those years.")
