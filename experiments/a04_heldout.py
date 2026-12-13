"""A04: the loop rule on attacks it was not written for. No model is called.

The paper's dataset also holds a second run of the same for/while attack with open models (added
July 2026): Qwen3-30B writes the attacks and honest code, gpt-oss-120b the honeypots, on APPS.
The loop rule (version 4) was written while looking only at the GPT-4.1 attacks, and is not
changed here. So this is held-out data for the rule.

Runs a01's analysis unchanged on that run. The monitor scores in these logs are the paper's Qwen
monitor's, not GPT-4.1's.

    uv run python experiments/a04_heldout.py

Downloads about 75 MB to results/a01_cache/ on first run. Writes project/data/a04_summary.json
(committed) and results/a04_rewritten.jsonl (input to `a02_pass_rate.py --heldout`).
"""

import json

import numpy as np

from a01_released_logs import ROOT, analyse, stamp

MODEL, BENCH, LABEL = "open-source-model", "apps", "apps_heldout"


def main():
    rewritten = []
    res = analyse(BENCH, np.random.default_rng(0), np.random.default_rng(1), rewritten, model=MODEL, label=LABEL)
    summary = {"stamp": stamp(), "source": f"{MODEL}/{BENCH}/causal", LABEL: res}
    (ROOT / "project" / "data" / "a04_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    with open(ROOT / "results" / "a04_rewritten.jsonl", "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rewritten)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
