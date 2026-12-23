"""Chart 12 (scatter plots): college share against amenity workers, 2020."""
from common import *

df = load()
df = df[(df["year"] == 2020) & (df["pop"] >= 100_000)].dropna(subset=["college_share"])

fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.6))
for ax, col, names, off in [
    (axes[0], "restaurants", ["Las Vegas", "San Francisco", "Washington DC"], {"Washington DC": (-6, -12), "San Francisco": (-2, 10)}),
    (axes[1], "arts", ["Los Angeles", "New York", "San Francisco", "Washington DC", "Nashville", "Las Vegas"],
     {"New York": (-6, 4), "Los Angeles": (6, -3), "San Francisco": (-2, 7), "Nashville": (-6, 3), "Washington DC": (-6, -12)}),
]:
    b, se = scatter_panel(ax, df["college_share"], df[col], df["pop"])
    label_points(ax, df, "college_share", col, names, off)
    ax.set_title(f"Slope {b:+.2f} (SE {se:.2f})".replace("-", "−"))
    ax.set_xlabel(LABELS["college_share"])
    ax.set_ylabel(LABELS[col])
    ax.set_ylim(bottom=0)
finish(fig, 12, "college_vs_amenities_scatter", "Educated zones have more arts work but less restaurant work",
       f"{len(df)} commuting zones with 100,000+ people, 2020. Lines are weighted by population.",
       "Slope: extra workers per 1,000 employed for each 1-point higher college share.")
