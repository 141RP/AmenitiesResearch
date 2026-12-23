"""Radar drawing used by charts 16 and 17."""
from common import *


def radar_axis(ax, labels, rings, ring_labels, top, fontsize=9.5):
    """Set up a polar axis with one spoke per label. Returns the spoke angles."""
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False)
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_xticks(angles, labels, color=INK, fontsize=fontsize)
    for text, a in zip(ax.get_xticklabels(), angles):
        s = np.sin(a)
        text.set_ha("center" if abs(s) < 0.1 else "left" if s > 0 else "right")
    ax.set_yticks(rings, ring_labels, fontsize=8, color=MUTED)
    ax.set_rlabel_position(180 / len(labels))
    ax.set_ylim(0, top)
    ax.spines["polar"].set_visible(False)
    return angles


def radar_line(ax, angles, values, color, label=None, fill=True, **kw):
    a = np.r_[angles, angles[0]]
    values = np.asarray(values, float)
    v = np.r_[values, values[0]]
    ax.plot(a, v, color=color, linewidth=2, label=label, **kw)
    if fill:
        ax.fill(a, v, color=color, alpha=0.10)
