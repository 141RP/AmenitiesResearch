"""Chart 16 (radar): which areas changed most nationally, 1980 = 100."""
from common import *
from radar import radar_axis, radar_line

SPOKES = {"college_share": "College share", "restaurants": "Restaurants\nand bars",
          "perf_arts": "Performing arts", "art_design": "Visual arts\nand design",
          "recreation": "Recreation", "wage_premium": "College wage\npremium"}
us = national(load())
index = 100 * us[list(SPOKES)] / us.loc[1980, list(SPOKES)]

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={"projection": "polar"})
angles = radar_axis(ax, SPOKES.values(), [100, 200, 300], ["100", "200", "300"], 330)
radar_line(ax, angles, index.loc[1980], MUTED, "1980 (= 100)", fill=False)
radar_line(ax, angles, index.loc[2000], BLUE, "2000")
radar_line(ax, angles, index.loc[2020], ORANGE, "2020")
ax.legend(loc="upper left", bbox_to_anchor=(-0.12, 1.08))
finish(fig, 16, "national_radar", "All six areas grew after 1980, recreation most of all",
       "US levels in 2000 and 2020 compared with 1980. A value of 200 means double the 1980 level.",
       "Amenity spokes are workers per 1,000 employed. Read the distance along each spoke, not the area.\n"
       "Part of recreation's rise by 2000 probably comes from new occupation codes in the 2000 census.")
