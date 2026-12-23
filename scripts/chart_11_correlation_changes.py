"""Chart 11 (correlation matrix): how changes from 1980 to 2020 move together."""
from common import *
from heatmap import SHORT, heatmap

ch = changes(load(), 1980, 2020, list(SHORT), min_pop=100_000)
fig = heatmap(weighted_corr(ch[list(SHORT)], ch["pop_0"]))
finish(fig, 11, "correlation_changes", "Zones that gained graduates also gained arts workers",
       f"Correlations of 1980–2020 changes across {len(ch)} zones with 100,000+ people in 1980, weighted by 1980 population",
       "Amenity rows are changes in workers per 1,000 employed. Population is the change in its log (its growth rate).")
