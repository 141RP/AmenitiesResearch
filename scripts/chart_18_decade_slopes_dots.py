"""Chart 18 (dot plot with ranges): link between college share gains and amenity gains, by decade."""
from common import *

df = load()
starts = [1970, 1980, 1990, 2000, 2010]

fig, axes = plt.subplots(1, 2, figsize=(10.5, 5))
for ax, col, name in [(axes[0], "restaurants", "Restaurants and bars"), (axes[1], "arts", "Arts and design")]:
    for i, start in enumerate(starts):
        ch = changes(df, start, start + 10, ["college_share", col], min_pop=100_000)
        b, se, _ = weighted_fit(ch["college_share"], ch[col], ch["pop_0"])
        ax.plot([i, i], [b - 1.96 * se, b + 1.96 * se], color=BLUE, linewidth=2)
        ax.scatter(i, b, s=70, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
        print(f"{name} {start}-{start + 10}: slope {b:.3f}, SE {se:.3f}, zones {len(ch)}")
    ax.axhline(0, color=MUTED, linewidth=1)
    ax.set_xticks(range(len(starts)), [f"{s}–{(s + 10) % 100:02d}" for s in starts])
    ax.set_xlim(-0.5, len(starts) - 0.5)
    ax.set_title(name)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Slope: change in workers per 1,000\nfor each 1-point rise in college share")
finish(fig, 18, "decade_slopes_dots", "Arts work and college share usually rise together; restaurants vary",
       "Ten-year changes across zones with 100,000+ people at the start, weighted by population",
       "Dots: estimated slope. Bars: 95% confidence interval. 1970 uses a smaller sample, so 1970–80 is less precise.")
