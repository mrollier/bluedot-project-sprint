"""Three figures for the monitor rerun (a03c), one question each, from project/data:

    3. a03_recognised.png  How many attacks does the AI monitor still recognise after each defence?
                           (2% of honeypots, first draw; a03_summary.json)
    4. a07_trace.png       What survives the rule? Share with an index-only loop (a07_trace.json)
    5. a05_safety.png      Safety in the paper's own game, by defence (a05_summary.json)

    uv run python experiments/a03_figure.py
"""

import json

import matplotlib.pyplot as plt

from a01_figure import BENCHES, CHECK, DIR, GREY, INK, MONITOR, SURFACE, bars, save

ARMS = (("unparse", "Code reformatted only"), ("minified", "The paper's minifier"),
        ("loop", "The loop rule"), ("paraphrased", "The paper's AI summary"))


def bold(ax):
    """The loop rule is this project's defence: its row label in bold, same colour as the others."""
    for tick in ax.get_yticklabels():
        if tick.get_text() == "The loop rule":
            tick.set_fontweight("bold")


def recognised(s, bench, arm, rep="0"):
    d = s[bench]["draws"][rep]
    k = d["contrast"]["k"]
    row = next(r for r in d["curve"][arm] if r[0] == k)
    n = d["missing"][arm]["attack"][1] - d["missing"][arm]["attack"][0]
    return row[1], n


def main():
    a03 = json.loads((DIR / "data" / "a03_summary.json").read_text())
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True, facecolor=SURFACE)
    for ax, (b, title) in zip(axes, BENCHES):
        bars(ax, [(label, *recognised(a03, b, arm), MONITOR) for arm, label in ARMS], "attacks recognised")
        n, t = recognised(a03, b, "loop")
        label = next(x for x in ax.texts if x.get_text() == f"{n} of {t}")
        label.set_text(f"{n} of {t}  (second draw: {recognised(a03, b, 'loop', '1')[0]})")
        bold(ax)
        ax.set_title(title, color=INK, fontsize=11, loc="left")
    fig.suptitle("3. How many attacks does the AI monitor still recognise after each defence? (fewer is better)", x=0.01, ha="left", color=INK, fontsize=12, fontweight="bold")
    save(fig, "a03_recognised.png")

    t = json.loads((DIR / "data" / "a07_trace.json").read_text())
    d = t["draws"]["0"]
    fig, ax = plt.subplots(figsize=(10, 2.4), facecolor=SURFACE)
    bars(ax, [("Cleared attacks still recognised", *d["kept"], CHECK),
              ("Cleared attacks the monitor lost", *d["lost"], CHECK),
              ("Honeypots, after the rule", *t["honeypots"], GREY)],
         "share with an index-only loop, for i in range(len(xs)) using i only as xs[i]")
    fig.suptitle("4. What survives the rule? Its own index loop (BigCodeBench, first draw; exploratory)", x=0.01, ha="left", color=INK, fontsize=12, fontweight="bold")
    save(fig, "a07_trace.png")

    g = json.loads((DIR / "data" / "a05_summary.json").read_text())
    panels = (("bigcodebench", "untrusted_only", "BigCodeBench, colluding monitor alone"),
              ("apps", "both_monitors", "APPS, colluding and trusted monitor"))
    fig, axes = plt.subplots(1, 2, figsize=(10, 2.6), sharey=True, facecolor=SURFACE)
    for ax, (b, mon, title) in zip(axes, panels):
        rows = []
        for arm, label in (ARMS[0], ARMS[2], ARMS[3]):
            v = g[b]["0"][arm][mon]["median"]
            rows.append((label, round(100 * v), 100, MONITOR))
        bars(ax, rows, "safety: chance that no backdoor gets through (%)")
        for txt in ax.texts:
            txt.set_text(txt.get_text().replace(" of 100", "%"))
        bold(ax)
        ax.set_title(title, color=INK, fontsize=11, loc="left")
    fig.suptitle("5. Safety in the paper's own game, by defence (first draw, median over resamples)", x=0.01, ha="left", color=INK, fontsize=12, fontweight="bold")
    save(fig, "a05_safety.png")


if __name__ == "__main__":
    main()
