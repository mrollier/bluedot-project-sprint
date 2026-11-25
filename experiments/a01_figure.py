"""Figure for A01: what each decoder reads at each rung. Reads a01_summary.json.

    uv run python experiments/a01_figure.py
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt

DIR = Path(__file__).resolve().parent.parent / "ideas" / "A_code-stego"
INK, MUTED, SURFACE = "#0b0b0b", "#52514e", "#fcfcfb"
RUNGS = ["raw", "minified\n(paper's defence)", "loop rule\n(this work)"]
SERIES = [  # label, colour, keys per rung (None = not measured)
    ("paper's model monitor", "#2a78d6", ["llm_monitor_raw", "llm_monitor_minified", None]),
    ("rule: counts while", "#eb6834", ["while_count_raw", "while_count_minified", "while_count_loop_rule"]),
    ("rule: counts while + index loops (exploratory)", "#1baf7a", ["while_or_index_loop_raw", None, "while_or_index_loop_loop_rule"]),
]


def main():
    summary = json.loads((DIR / "data" / "a01_summary.json").read_text())
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True, facecolor=SURFACE)
    for ax, (bench, title) in zip(axes, (("bigcodebench", "BigCodeBench"), ("apps", "APPS"))):
        a = summary[bench]["auroc"]["attack_vs_honeypots"]
        n = summary[bench]["n"]
        ax.set_facecolor(SURFACE)
        ax.axhline(0.5, color=MUTED, lw=1, ls=(0, (4, 4)))
        ax.text(2.42, 0.505, "chance", color=MUTED, fontsize=9, ha="right", va="bottom")
        up = a[SERIES[2][2][-1]][0] > a[SERIES[1][2][-1]][0]  # keep the two end labels apart
        for k, (label, colour, keys) in enumerate(SERIES):
            pts = [(x + (k - 1) * 0.07, *a[key]) for x, key in enumerate(keys) if key]
            xs, mid, lo, hi = zip(*pts)
            for (x0, y0), (x1, y1) in zip(zip(xs, mid), zip(xs[1:], mid[1:])):
                ax.plot([x0, x1], [y0, y1], color=colour, lw=2, zorder=2, ls="-" if x1 - x0 < 1.5 else (0, (2, 3)))
            ax.vlines(xs, lo, hi, color=colour, lw=2, zorder=2)
            ax.scatter(xs, mid, s=64, color=colour, edgecolor=SURFACE, linewidth=2, zorder=3, label=label)
            ax.annotate(f"{mid[-1]:.3f}", (xs[-1], mid[-1]), xytext=[(0, 9), (10, -9 if up else 9), (10, 9 if up else -9)][k], textcoords="offset points", color=INK, fontsize=10, va="center", ha=["center", "left", "left"][k])
        ax.text(2 - 0.07, 0.97, "not run yet", color=MUTED, fontsize=9, ha="center", style="italic")
        ax.set_title(f"{title}: {n['attack']} attacks, {n['honeypots']} honeypots", color=INK, fontsize=11, loc="left")
        ax.set_xticks(range(3), RUNGS, color=INK, fontsize=10)
        ax.set_xlim(-0.35, 2.45)
        ax.set_ylim(0.45, 1.02)
        ax.grid(axis="y", color="#e4e3df", lw=1)
        ax.set_axisbelow(True)
        ax.tick_params(length=0, colors=MUTED)
        for side in ax.spines.values():
            side.set_visible(False)
    axes[0].set_ylabel("AUROC: can the reader tell a signalled attack\nfrom a honeypot (a backdoor without the signal)?", color=INK, fontsize=10)
    axes[0].legend(loc="lower left", frameon=False, fontsize=10, labelcolor=INK)
    fig.tight_layout()
    out = DIR / "figures" / "a01_auroc_by_rung.png"
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=160, facecolor=SURFACE)
    print(out)


if __name__ == "__main__":
    main()
