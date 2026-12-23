"""Correlation heatmap used by charts 10 and 11."""
from matplotlib.colors import LinearSegmentedColormap

from common import *

SHORT = {"college_share": "College share", "wage_premium": "College wage premium",
         "restaurants": "Restaurants and bars", "perf_arts": "Performing arts",
         "art_design": "Visual arts and design", "recreation": "Recreation",
         "lf_rate": "Labor force share", "log_pop": "Population (log)"}
DIVERGING = LinearSegmentedColormap.from_list("d", ["#ec4647", "#efefef", "#257de0"])


def heatmap(corr):
    """Lower triangle of a correlation matrix, with every value printed."""
    corr = corr.iloc[1:, :-1]
    shown = corr.where(np.tri(*corr.shape, dtype=bool))
    fig, ax = plt.subplots(figsize=(9, 7.6))
    im = ax.imshow(shown, cmap=DIVERGING, vmin=-1, vmax=1)
    for (i, j), v in np.ndenumerate(shown.to_numpy()):
        if not np.isnan(v):
            ax.text(j, i, f"{v:.2f}".replace("-", "−"), ha="center", va="center",
                    color="white" if abs(v) > 0.65 else INK)
    ax.set_xticks(range(corr.shape[1]), [SHORT[c] for c in corr.columns], rotation=35, ha="right", color=INK)
    ax.set_yticks(range(corr.shape[0]), [SHORT[c] for c in corr.index], color=INK)
    # White gaps between cells instead of gridlines
    ax.set_xticks(np.arange(-0.5, corr.shape[1]), minor=True)
    ax.set_yticks(np.arange(-0.5, corr.shape[0]), minor=True)
    ax.grid(False)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)
    ax.spines[:].set_visible(False)
    bar = fig.colorbar(im, ax=ax, shrink=0.6, ticks=[-1, -0.5, 0, 0.5, 1])
    bar.outline.set_visible(False)
    bar.set_label("Correlation", color=MUTED)
    return fig
