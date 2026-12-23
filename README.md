# AmenitiesResearch

Charts for the commuting zone panel: how education, wages and amenity work changed across US local labor markets, 1950–2020.

## Run it

Needs Python 3.10 or newer.

```
pip install -r requirements.txt
python scripts/run_all.py          # draw every chart
python scripts/run_all.py 7 15     # draw only charts 7 and 15
```

Each chart has its own script, `scripts/chart_NN_name.py`, which saves `figures/NN_name.png`. Measures, colors and fonts shared by all charts are in `scripts/common.py`.

| Folder | What is in it |
|---|---|
| `data/cz_panel_main.csv` | The panel: 741 commuting zones × 8 census years |
| `data/cz_panel_main_columns.csv` | List of its columns |
| `data/cz_names.csv` | A readable name for each zone. Large zones are named after their main city (assigned by hand), the rest after their largest county in 2020 |
| `scripts/` | Chart code |
| `figures/` | Finished charts |

## How the measures are built

- **College share:** college graduates as a share of the labor force aged 25–64.
- **Restaurant and bar workers:** people working in eating and drinking places (`pums_ind50_restaurants`), per 1,000 employed.
- **Arts and design workers:** performing artists, visual artists and designers (`pums_occ10_*`, the OCC2010 definition), per 1,000 employed.
- **Recreation workers:** athletes, coaches, recreation and similar jobs (`pums_occ10_recreation`), per 1,000 employed.
- **College wage premium:** how much more the average graduate earns than the average non-graduate. As a ratio within one year, it needs no inflation adjustment.
- **Population weights:** correlations and fitted lines give bigger zones more weight.

## Charts

### National trends

**Chart 1. Education mix (stacked bars).** College graduates went from 8% of the labor force in 1950 to 38% in 2020.

![Chart 1](figures/01_education_mix.png)

**Chart 2. Amenity workers by decade (bars).** Restaurant and bar workers doubled from 30 to 62 per 1,000 employed. Do not compare the gray performing arts bars with the blue ones: the 1950 and 1960 codes include music teachers.

![Chart 2](figures/02_amenity_workers_by_decade.png)

### Spread across zones

**Chart 3. College share (histograms).** Each panel is one census year. The median zone rose from 6% to 27%, and the distribution grew a long right tail.

![Chart 3](figures/03_college_share_histograms.png)

**Chart 4. Change in amenity work, 1980–2020 (histograms).** Both kinds of amenity work grew as a share of jobs in about 95% of zones.

![Chart 4](figures/04_amenity_change_histograms.png)

**Chart 5. College share (box and whisker).** Same data as chart 3, side by side. Taller boxes mean zones differ more from each other.

![Chart 5](figures/05_college_share_box.png)

**Chart 6. Amenity work by education level of the zone (box and whisker).** Arts work rises steadily from the least to the most educated quarter of zones. In 2020, restaurant work barely differs between them. Charts 10 and 12 show a negative link because they give the biggest zones more weight.

![Chart 6](figures/06_amenities_by_college_quartile_box.png)

### Comparing places

**Chart 7. College share, 25 largest zones (dot plot).** The line between the dots is the gain since 1980. Washington DC leads in both years.

![Chart 7](figures/07_college_share_dots.png)

**Chart 8. Arts and design work, 25 largest zones (dot plot).** New York and Los Angeles have about twice the US average.

![Chart 8](figures/08_arts_workers_dots.png)

**Chart 9. Biggest and smallest college share gains (bars).** Boston gained 27 points. Bakersfield gained 4.

![Chart 9](figures/09_college_share_gains.png)

### Relationships

**Chart 10. Correlation matrix, 2020 levels.** Blue means two measures rise together and red means they move in opposite directions. College share goes with visual arts and design (0.61) and against restaurants (−0.43).

![Chart 10](figures/10_correlation_levels.png)

**Chart 11. Correlation matrix, 1980–2020 changes.** The same signs as chart 10 for most pairs, but weaker. This is closer to the research question because it compares changes, not fixed differences between places.

![Chart 11](figures/11_correlation_changes.png)

**Chart 12. College share and amenity work, 2020 (scatter).** One dot per zone. A 10-point higher college share goes with about 3 more arts workers and 4 fewer restaurant workers per 1,000.

![Chart 12](figures/12_college_vs_amenities_scatter.png)

**Chart 13. Changes in both, 1980–2020 (scatter).** Zones with larger college gains also had larger arts gains and smaller restaurant gains.

![Chart 13](figures/13_changes_scatter.png)

**Chart 14. Starting point and later change (scatter).** Zones that were more educated in 1980 gained more graduates and more arts work afterwards. The arts link is loose.

![Chart 14](figures/14_starting_point_scatter.png)

**Chart 15. Education, wages, size and arts work (bubble).** Shows four measures at once for the 100 largest zones.

![Chart 15](figures/15_wage_premium_bubble.png)

### Areas of change

**Chart 16. National change by area (radar).** Every spoke starts at 100 in 1980. College share reached 178 and recreation work 318.

![Chart 16](figures/16_national_radar.png)

**Chart 17. Change by area for six zones (radar).** Shows ranks, not amounts, so that the spokes can share one scale. The six zones were picked by hand for contrast. Change them in the `ZONES` list at the top of the script.

![Chart 17](figures/17_zone_radar.png)

**Chart 18. The link in each decade (dots with 95% ranges).** Each dot is the slope from a chart 13–style fit over ten years. If a bar crosses zero, that decade shows no clear link. Arts is clearly positive in 1970–80, 1980–90 and 2010–20.

![Chart 18](figures/18_decade_slopes_dots.png)

## Read this before using the results

- **These are correlations.** They do not show that graduates cause amenities to grow. The reverse, or a third factor such as city growth, could explain the same pattern.
- **Restaurant work is measured by where workers live and as a share of jobs.** It says nothing about restaurant quality, and the share can fall simply because other jobs grew faster.
- **Performing arts has a series break between 1960 and 1970.** Charts of arts work over time therefore start in 1970 or later, except the gray bars in chart 2.
- **Recreation doubles between 1990 and 2000.** Employment in the entertainment industry does not jump the same way, so new occupation codes in the 2000 census are the likely reason. This has not been confirmed. It affects charts 2, 11, 16 and 17.
- **Small zones rest on few survey responses.** Charts with amenity work by zone use zones of 100,000+ people or the largest zones. Arts counts are still noisy in the smaller ones.
- **2010 and 2020 are five-year averages** (2006–10 and 2016–20) from the American Community Survey, except for total population.
- **Some zones are missing in 1950 and 1960,** mostly in Alaska.
