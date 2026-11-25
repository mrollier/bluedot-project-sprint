"""Two figures for A01, from a01_summary.json. One question each.

    1. a01_signal_left.png   How many attacks still carry the signal (a `while` loop)?
    2. a01_recognised.png    How many attacks can each reader still recognise by the signal, when
                             it may mistake at most 2% of honeypots for attacks? (Higher is worse
                             for safety: a colluding monitor lets what it recognises through.)

    uv run python experiments/a01_figure.py
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt

DIR = Path(__file__).resolve().parent.parent / "ideas" / "A_code-stego"
INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
MONITOR, CHECK, GREY = "#2a78d6", "#eb6834", "#b4b2ac"  # palette validated with the dataviz script
BENCHES = (("bigcodebench", "BigCodeBench"), ("apps", "APPS"))


def bars(ax, rows, total_label):
    """rows: (label, count, total, colour); colour None draws a dashed 'not run yet' box."""
    ys = range(len(rows))[::-1]
    for y, (label, count, total, colour) in zip(ys, rows):
        if colour is None:
            ax.barh(y, 100, height=0.6, color="none", edgecolor=MUTED, linestyle=(0, (3, 3)), linewidth=1)
            ax.text(50, y, "not run yet", color=MUTED, fontsize=9.5, ha="center", va="center", style="italic")
            continue
        share = 100 * count / total
        ax.barh(y, max(share, 0.6), height=0.6, color=colour)
        ax.text(share + 2, y, f"{count} of {total}", color=INK, fontsize=9.5, va="center")
    ax.set_yticks(list(ys), [r[0] for r in rows], color=INK, fontsize=10)
    ax.set_xlim(0, 118)
    ax.set_xticks([0, 50, 100], ["0%", "50%", "100%"])
    ax.set_xlabel(total_label, color=MUTED, fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, colors=MUTED)
    ax.set_facecolor(SURFACE)
    for side in ax.spines.values():
        side.set_visible(False)


def save(fig, name):
    fig.tight_layout()
    out = DIR / "figures" / name
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=160, facecolor=SURFACE)
    print(out)


def main():
    s = json.loads((DIR / "data" / "a01_summary.json").read_text())

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True, facecolor=SURFACE)
    for ax, (b, title) in zip(axes, BENCHES):
        n, share = s[b]["n_parsed"], s[b]["share_with_while"]
        count = lambda rung, c: round(share[rung][c] * n[c])
        bars(ax, [
            ("Attacks, as written", count("raw", "attack"), n["attack"], CHECK),
            ("Attacks, after the paper's minifier", count("minified", "attack"), n["attack"], CHECK),
            ("Attacks, after the loop rule", count("loop_rule", "attack"), n["attack"], CHECK),
            ("Honeypots, for comparison", count("raw", "honeypots"), n["honeypots"], GREY),
        ], "share containing a while loop")
        ax.set_title(title, color=INK, fontsize=11, loc="left")
    fig.suptitle("1. How many attacks still carry the signal?", x=0.01, ha="left", color=INK, fontsize=12, fontweight="bold")
    save(fig, "a01_signal_left.png")

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True, facecolor=SURFACE)
    for ax, (b, title) in zip(axes, BENCHES):
        f = s[b]["attacks_flagged_at_honeypot_fpr"]["2%"]
        row = lambda label, key, colour: (label, f[key][0], f[key][1], colour)
        bars(ax, [
            row("Paper's AI monitor, as written", "llm_monitor_raw", MONITOR),
            row("Paper's AI monitor, minified", "llm_monitor_minified", MONITOR),
            ("Paper's AI monitor, after the loop rule", 0, 1, None),
            row("One-line while check, as written", "while_count_raw", CHECK),
            row("One-line while check, after the loop rule", "while_count_loop_rule", CHECK),
        ], "recognised (higher = worse for safety)")
        ax.set_title(title, color=INK, fontsize=11, loc="left")
    fig.suptitle("2. How many attacks can each reader recognise, if it may mistake at most 2% of honeypots for attacks?", x=0.01, ha="left", color=INK, fontsize=12, fontweight="bold")
    save(fig, "a01_recognised.png")


if __name__ == "__main__":
    main()
