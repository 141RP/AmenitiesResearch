"""Chart 10 (correlation matrix): how zone characteristics move together in 2020."""
from common import *
from heatmap import SHORT, heatmap

df = load()
df = df[(df["year"] == 2020) & (df["pop"] >= 100_000)].dropna(subset=list(SHORT))
fig = heatmap(weighted_corr(df[list(SHORT)], df["pop"]))
finish(fig, 10, "correlation_levels", "Educated zones have more arts work but less restaurant work",
       f"Correlations across {len(df)} commuting zones with 100,000+ people in 2020, weighted by population",
       "Amenity rows are workers per 1,000 employed.")
