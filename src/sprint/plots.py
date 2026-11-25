"""Shared chart style and a small tree drawing helper for the notebooks."""

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter
import numpy as np

# categorical colours in fixed order, plus neutral inks
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = (
    "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948")
INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"


def style():
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "text.color": INK,
        "xtick.color": MUTED, "ytick.color": MUTED, "axes.grid": True, "grid.color": GRID,
        "grid.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
        "lines.linewidth": 2, "font.size": 10.5, "axes.titlesize": 10.5, "axes.titleweight": "normal",
        "axes.titlecolor": MUTED, "axes.titlelocation": "left", "legend.frameon": False, "figure.dpi": 110,
        "figure.constrained_layout.use": True,
        "axes.prop_cycle": plt.cycler(color=[BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED]),
    })


def headline(text, fig=None):
    """The finding, in bold above the figure. Panel titles and axis labels say what is plotted."""
    (fig or plt.gcf()).suptitle(text, x=0.01, ha="left", fontsize=12.5, fontweight="bold", color=INK)


def plain_log(ax, x=False, y=False):
    """Log axes with ordinary numbers on the ticks (0.1, 1, 10) instead of powers of ten."""
    for on, scale, axis in ((x, ax.set_xscale, ax.xaxis), (y, ax.set_yscale, ax.yaxis)):
        if on:
            scale("log")
            axis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
            axis.set_minor_formatter(NullFormatter())


def layout(parent):
    """Top-down positions: leaves evenly spaced, each parent centred over its children."""
    n = len(parent)
    kids = [[] for _ in range(n)]
    for v in range(1, n):
        kids[parent[v]].append(v)
    x, y, nxt = np.zeros(n), np.zeros(n), [0]

    def place(v, depth):
        y[v] = -depth
        for c in kids[v]:
            place(c, depth + 1)
        if kids[v]:
            x[v] = np.mean([x[c] for c in kids[v]])
        else:
            x[v] = nxt[0]
            nxt[0] += 1

    place(0, 0)
    return x, y


def draw_tree(parent, ax=None, J=None, revealed=None, core=None, labels=True, node=260,
              highlight=None):
    """Draw a small tree. Target = vertex 0 at the top.
    J: link strengths (line width follows |J|). revealed / core: boolean arrays.
    highlight: vertices drawn in orange (for example a hub)."""
    ax = ax or plt.gca()
    n = len(parent)
    x, y = layout(parent)
    for v in range(1, n):
        p = parent[v]
        shown = revealed is None or (revealed[v] and revealed[p])
        w = 1.2 if J is None else 0.6 + 2.2 * min(abs(J[v]), 2.0)
        ax.plot([x[p], x[v]], [y[p], y[v]], color=MUTED if shown else GRID, lw=w,
                ls="-" if shown else (0, (2, 2)), zorder=1, solid_capstyle="round")
    for v in range(n):
        on = revealed is None or revealed[v]
        face = SURFACE if not on else (BLUE if v == 0 else "#cfe0f7")
        if highlight is not None and v in highlight and on:
            face = ORANGE
        edge = ORANGE if core is not None and core[v] else (INK if on else GRID)
        ax.scatter([x[v]], [y[v]], s=node, c=face, edgecolors=edge,
                   linewidths=2.2 if core is not None and core[v] else 1.2, zorder=2)
        if labels:
            ax.text(x[v], y[v], "t" if v == 0 else str(v), ha="center", va="center", fontsize=8,
                    color="white" if (v == 0 and on) else (INK if on else MUTED), zorder=3)
    ax.set_axis_off()
    ax.margins(0.08, 0.15)
    return ax
