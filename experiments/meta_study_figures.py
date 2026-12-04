"""Figures for project/meta-study.md, from project/data/meta_study_notes.json. $0, seconds.

    uv run python experiments/meta_study_figures.py
"""
import json
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "project" / "figures"
INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, ORANGE, GREY = "#2a78d6", "#eb6834", "#b4b2ac"  # same validated pair as a01_figure.py
BLUE_LIGHT = "#a9c9ef"

records = json.load(open(ROOT / "project" / "data" / "meta_study_notes.json"))
# Pairs of notes that report one study (skaf/mccarthy, mahbub/taslim): count each study once.
studies = [r for r in records if not (r["same_study_as"] and r["key"] > r["same_study_as"])]


def style(ax):
    ax.set_facecolor(SURFACE)
    ax.tick_params(length=0, colors=MUTED, labelsize=9.5)
    for s in ax.spines.values():
        s.set_visible(False)


def open_questions():
    codes = [("OQ1", "Shared parameters → correlated behaviour?\n(Korbak et al. 2025)"),
             ("OQ2", "Is monitor decorrelation easy to verify?\n(Clymer et al. 2024)"),
             ("OQ3", "Do other collusion signals work as well?\n(Greenblatt et al. 2024)"),
             ("OQ4", "Do copies coordinate better than mixed pairs?\n(Järviniemi 2024)"),
             ("OQ5", "Do solution-choice signals in code\nsurvive rewriting?"),
             ("OQ6", "A deterministic rewrite as defence:\nnovel? costly?")]
    verdicts = [("answers", BLUE), ("partly", BLUE_LIGHT), ("no", GREY)]
    fig, ax = plt.subplots(figsize=(9, 4.6), facecolor=SURFACE)
    for y, (code, label) in enumerate(reversed(codes)):
        c = Counter(r["oq_verdict"][code] for r in studies if code in r["oq_verdict"])
        left = 0
        for v, colour in verdicts:
            if c[v]:
                ax.barh(y, c[v], left=left, height=0.6, color=colour, edgecolor=SURFACE, linewidth=2)
                ax.text(left + c[v] / 2, y, str(c[v]), ha="center", va="center", fontsize=9,
                        color=SURFACE if v == "answers" else INK)
            left += c[v]
    ax.set_yticks(range(len(codes)), [label for _, label in reversed(codes)], color=INK, fontsize=9)
    ax.set_xlabel("studies that bear on the question", color=MUTED, fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    style(ax)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, c in verdicts]
    ax.legend(handles, ["answers it", "partly (neighbouring setting)", "discusses, no evidence"],
              loc="upper center", bbox_to_anchor=(0.35, -0.16), ncol=3, frameon=False, fontsize=9)
    fig.suptitle("A. Six open questions: almost no study answers one directly", x=0.01, ha="left",
                 color=INK, fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "meta_open_questions.png", dpi=160, facecolor=SURFACE)


def evidence_map():
    rows = ["surface-syntax", "identifiers/names", "literals/constants", "structure/control-flow",
            "semantic/solution-choice", "behaviour/side-effect"]
    cols = ["none", "minifier/redaction", "canonicaliser/deterministic-rewrite", "paraphrase-LLM",
            "summary", "trusted-monitor", "honeypots"]
    col_labels = ["no defence", "minifier,\nredaction", "deterministic\nrewrite", "LLM\nparaphrase",
                  "LLM\nsummary", "trusted\nmonitor", "honeypots"]
    m = np.array([[sum(r_ in s["signal_level"] and c in s["defence_tested"] for s in studies)
                   for c in cols] for r_ in rows])
    fig, ax = plt.subplots(figsize=(9, 4.2), facecolor=SURFACE)
    ax.imshow(m, cmap="Blues", vmin=0, vmax=m.max() * 1.15, aspect="auto")
    for i in range(len(rows)):
        for j in range(len(cols)):
            ax.text(j, i, m[i, j], ha="center", va="center", fontsize=10,
                    color=SURFACE if m[i, j] > m.max() * 0.6 else INK)
    # The follow-up's cell: a wink in the choice of solution against any rule-based (no-AI) rewrite.
    i, j = rows.index("semantic/solution-choice"), cols.index("minifier/redaction")
    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 2, 1, fill=False, edgecolor=ORANGE, lw=3, zorder=5, clip_on=False))
    ax.set_xticks(range(len(cols)), col_labels, fontsize=9, color=INK)
    ax.set_yticks(range(len(rows)), ["surface syntax", "names", "constants", "structure, control flow",
                                     "choice of solution", "behaviour"], fontsize=9.5, color=INK)
    ax.set_xticks(np.arange(len(cols) + 1) - 0.5, minor=True)
    ax.set_yticks(np.arange(len(rows) + 1) - 0.5, minor=True)
    ax.grid(which="minor", color=SURFACE, lw=2)
    style(ax)
    ax.set_xlabel("defence tested", color=MUTED, fontsize=9.5)
    ax.set_ylabel("where the hidden signal lives", color=MUTED, fontsize=9.5)
    fig.suptitle("B. Where the evidence is (orange: rule-based step and solution-choice wink in one study)",
                 x=0.01, ha="left", color=INK, fontsize=11.5, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "meta_evidence_map.png", dpi=160, facecolor=SURFACE)


# Self-recognition alone (no colluding partner) does not count as colluding or coordinating.
COLLUDE = {"pre-agreed (causal)", "schelling/acausal", "emergent-under-training"}


def pairings():
    """Among studies where models collude or coordinate: same model or different models, by year."""
    years = [2023, 2024, 2025, 2026]
    groups = [("same model", False, ORANGE), ("different models", True, BLUE)]
    fig, ax = plt.subplots(figsize=(9, 3.2), facecolor=SURFACE)
    x = np.arange(len(years))
    for k, (label, value, colour) in enumerate(groups):
        n = [sum(s["year"] == y and s["cross_model"] is value and bool(COLLUDE & set(s["collusion_or_signal_type"]))
                 for s in studies) for y in years]
        ax.bar(x + (k - 0.5) * 0.36, n, width=0.34, color=colour, label=label)
        for xi, v in zip(x, n):
            ax.text(xi + (k - 0.5) * 0.36, v + 0.3, str(v), ha="center", fontsize=9, color=INK)
    ax.set_ylim(0, ax.get_ylim()[1] * 1.1)
    ax.set_xticks(x, [str(y) for y in years], color=INK)
    ax.set_ylabel("studies", color=MUTED, fontsize=9.5)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    style(ax)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    fig.suptitle("C. Studies where models collude or coordinate: copies of one model, or different models?",
                 x=0.01, ha="left", color=INK, fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "meta_pairings.png", dpi=160, facecolor=SURFACE)


def weaknesses():
    c = Counter(t for s in studies for t in s["main_weaknesses"]["tags"])
    top = c.most_common(10)[::-1]
    fig, ax = plt.subplots(figsize=(9, 3.6), facecolor=SURFACE)
    ax.barh(range(len(top)), [v for _, v in top], height=0.6, color=BLUE)
    for y, (_, v) in enumerate(top):
        ax.text(v + 0.3, y, str(v), va="center", fontsize=9, color=INK)
    ax.set_yticks(range(len(top)), [t.replace("-", " ") for t, _ in top], color=INK, fontsize=9.5)
    ax.set_xlabel(f"studies (of {len(studies)}) whose note names this weakness", color=MUTED, fontsize=9.5)
    ax.grid(axis="x", color=GRID, lw=1)
    ax.set_axisbelow(True)
    style(ax)
    fig.suptitle("D. The weaknesses the notes name most often", x=0.01, ha="left", color=INK,
                 fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "meta_weaknesses.png", dpi=160, facecolor=SURFACE)


if __name__ == "__main__":
    for f in (open_questions, evidence_map, pairings, weaknesses):
        f()
    print(f"{len(studies)} studies from {len(records)} notes; figures in {OUT}")
