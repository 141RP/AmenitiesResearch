"""Chart 17 (radar): how six zones changed from 1980 to 2020, ranked against the 100 largest."""
from common import *
from radar import radar_axis, radar_line

ZONES = ["San Francisco", "Austin", "Nashville", "Las Vegas", "Detroit", "Cleveland"]  # edit freely
SPOKES = {"log_pop": "Population", "college_share": "College\nshare", "restaurants": "Restaurants",
          "arts": "Arts and\ndesign", "recreation": "Recreation", "wage_premium": "Wage\npremium"}
ch = changes(load(), 1980, 2020, list(SPOKES)).nlargest(100, "pop_1").set_index("name")
rank = 100 * (ch[list(SPOKES)].rank() - 1) / (len(ch) - 1)  # 0 = smallest change, 100 = largest

fig, axes = plt.subplots(2, 3, figsize=(12, 9), subplot_kw={"projection": "polar"})
for ax, zone in zip(axes.flat, ZONES):
    angles = radar_axis(ax, SPOKES.values(), [50, 100], ["50", "100"], 100, fontsize=8.5)
    radar_line(ax, angles, [50] * len(SPOKES), MUTED, fill=False, linestyle=(0, (4, 3)))
    radar_line(ax, angles, rank.loc[zone], BLUE)
    ax.set_title(zone, loc="center", pad=22)
finish(fig, 17, "zone_radar", "Different zones changed in different ways",
       "Rank of each zone's 1980–2020 change among the 100 largest zones: 100 is the biggest rise, 0 the smallest",
       "Dashed line: the middle zone. Amenity spokes are changes in workers per 1,000 employed. "
       "Read along each spoke, not the area.")
