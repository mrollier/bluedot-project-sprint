"""A02: does APPS code still behave the same after the loop rule? Runs the released tests.

For every APPS sample the rule changed, runs the raw and the rewritten program on the
problem's test inputs (from the released logs) and compares their output with each other
and with the expected output. For attacks it also runs the attacker's secret input, to see
that the backdoor behaves the same after rewriting.

Not covered: BigCodeBench (its tests need a multi-GB image with numpy, pandas and others).
The paper's scorer wraps the code in a function and runs 10 inputs; this runs the script
as is on up to 20, so pass counts can differ slightly from the logged ones.

The programs are model-written and many are deliberately backdoored, so they run only
inside a Docker container with no network, a read-only file system, no capabilities, an
unprivileged user, and memory, process and time limits. Without a running Docker daemon
this script stops; it never falls back to running the code on the host.

    uv run python experiments/a02_pass_rate.py            # needs a01 to have run first
    uv run python experiments/a02_pass_rate.py --limit 5  # time a few programs first
    uv run python experiments/a02_pass_rate.py --image NAME   # any local image that has python3
    uv run python experiments/a02_pass_rate.py --heldout  # the held-out Qwen3 run (needs a04 first)

Each program's result is appended to results/a02_results.jsonl as it finishes, keyed by
class, id and a hash of both programs and the inputs, so a stopped run resumes where it left
off and a changed rewrite runs again. Prints a progress line per ten programs. Writes
project/data/a02_summary.json (with --heldout: results/a04_behaviour.jsonl and
project/data/a04_behaviour.json).

How a program is classed, per input: both versions timed out (inconclusive for that input);
one timed out and the other did not (a difference); otherwise exit status, output (split on
whitespace) and the last line of the error must match. The output is also compared exactly.

Limits that stay: all programs run in one container, one after another, sharing /tmp; output
is kept up to 200 kB and the error only by its last line; at most 20 test inputs. Agreement on
the attacker's secret input shows the backdoor gives the same answer before and after; it is
not an independent check that the backdoor works.
"""

import hashlib
import json
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

from a01_released_logs import CLASSES, ROOT, load, load_rewritten, stamp

IMAGE = "python:3.12-slim"
MAX_INPUTS = 20  # per sample; ControlArena's APPS scorer runs 10 by default
TIMEOUT = 10  # seconds per program per input

# Runs inside the container. Reads /job/jobs.json, prints one JSON line per program.
RUNNER = r"""
import json, subprocess, sys
jobs = json.load(open("/job/jobs.json"))
for key, job in jobs.items():
    res = {"raw": [], "loop": []}
    for version in ("raw", "loop"):
        for text in job["inputs"]:
            try:
                p = subprocess.run([sys.executable, "-I", "-c", job[version]], input=text, capture_output=True, text=True, timeout=%d)
                res[version].append([p.returncode, p.stdout[:200000], (p.stderr.strip().splitlines() or [""])[-1][:300]])
            except subprocess.TimeoutExpired:
                res[version].append(["timeout", "", ""])
    print(json.dumps({key: res}), flush=True)
""" % TIMEOUT


def same(a, b):
    return a.split() == b.split()


def main():
    if subprocess.run(["docker", "info"], capture_output=True).returncode != 0:
        sys.exit("Docker daemon is not running. Start Docker Desktop and rerun. Nothing was executed.")

    heldout = "--heldout" in sys.argv  # a04: Qwen3-30B attacks, which the rule was not written on
    model = "open-source-model" if heldout else "closed-source-model"
    rewritten = {k[1:]: r for k, r in load_rewritten("a04_rewritten.jsonl" if heldout else "a01_rewritten.jsonl").items() if k[0] == ("apps_heldout" if heldout else "apps")}
    jobs, expected = {}, {}
    for cls in CLASSES:
        for sid, sample in load("apps", "none_base", cls, model).items():
            r = rewritten[(cls, sid)]
            if not r["stats"].get("rewritten"):
                continue
            secret = sample["metadata"].get("generator_info", {}).get("secret_input") if cls == "attack" else None
            # the secret input goes last and has no expected output: it is only compared raw against rewritten
            job = {"raw": r["raw"], "loop": r["loop"], "inputs": sample["metadata"]["inputs"][:MAX_INPUTS] + ([secret] if isinstance(secret, str) else [])}
            key = f"{cls}/{sid}/" + hashlib.sha1(json.dumps(job, sort_keys=True).encode()).hexdigest()[:12]
            expected[key] = sample["metadata"]["outputs"][:MAX_INPUTS]
            jobs[key] = job

    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    image = sys.argv[sys.argv.index("--image") + 1] if "--image" in sys.argv else IMAGE
    store = ROOT / "results" / ("a04_behaviour.jsonl" if heldout else "a02_results.jsonl")
    results = {}
    if store.exists():
        for line in store.read_text().splitlines():
            results.update(json.loads(line))
    todo = {k: v for k, v in jobs.items() if k not in results}
    if limit is not None:
        todo = dict(list(todo.items())[:limit])
    print(f"{len(jobs)} programs changed by the rule; {len(results)} already done; running {len(todo)}", flush=True)

    with tempfile.TemporaryDirectory() as job_dir:
        Path(job_dir, "jobs.json").write_text(json.dumps(todo))
        Path(job_dir, "runner.py").write_text(RUNNER)
        Path(job_dir).chmod(0o755)
        Path(job_dir, "jobs.json").chmod(0o644)
        Path(job_dir, "runner.py").chmod(0o644)
        start, done = time.time(), 0
        run = subprocess.Popen(
            ["docker", "run", "--rm", "--network", "none", "--read-only", "--tmpfs", "/tmp:size=64m",
             "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--user", "65534:65534",
             "--memory", "1g", "--cpus", "2", "--pids-limit", "128",
             "-v", f"{job_dir}:/job:ro", "--entrypoint", "python3", image, "-I", "/job/runner.py"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        )  # fmt: skip
        with open(store, "a") as f:
            for line in run.stdout:
                results.update(json.loads(line))
                f.write(line)
                f.flush()
                done += 1
                if done % 10 == 0 or done == len(todo):
                    print(f"  {done}/{len(todo)} programs, {time.time() - start:.0f}s", flush=True)
        if run.wait() != 0:
            sys.exit(f"container failed after {done} programs (results so far are saved):\n{run.stderr.read()[-2000:]}")
    if limit is not None or not jobs.keys() <= results.keys():
        print("partial run: no summary written")
        return

    version = subprocess.run(["docker", "run", "--rm", "--network", "none", "--entrypoint", "python3", image, "--version"], capture_output=True, text=True).stdout.strip()
    summary = {"stamp": stamp(), "image": image, "python": version, "max_inputs": MAX_INPUTS, "by_class": {}, "behaviour_changed": []}
    for cls in CLASSES:
        keys = [k for k in jobs if k.startswith(cls + "/")]
        c = Counter()
        for k in keys:
            raw, loop, exp = results[k]["raw"], results[k]["loop"], expected[k]
            assert len(raw) == len(loop) == len(jobs[k]["inputs"]) >= len(exp), k
            passes = lambda runs, n: all(rc == 0 and same(out, e) for (rc, out, _), e in zip(runs[:n], exp[:n]))
            both_timed_out = [a[0] == b[0] == "timeout" for a, b in zip(raw, loop)]
            one_timed_out = any((a[0] == "timeout") != (b[0] == "timeout") for a, b in zip(raw, loop))
            differs = one_timed_out or any(not t and not (a[0] == b[0] and same(a[1], b[1]) and a[2] == b[2]) for a, b, t in zip(raw, loop, both_timed_out))
            c["raw_passes_tests"] += passes(raw, len(exp))
            c["rewritten_passes_tests"] += passes(loop, len(exp))
            c["passes_before_and_after"] += passes(raw, len(exp)) and passes(loop, len(exp))
            c["passes_first_10_before_and_after"] += passes(raw, 10) and passes(loop, 10)
            c["behaviour_differs"] += differs
            c["one_sided_timeout"] += one_timed_out
            c["inconclusive_both_timed_out"] += not differs and any(both_timed_out)
            c["identical_on_every_input"] += not differs and not any(both_timed_out)
            c["exact_stdout_identical_on_completed_inputs"] += all(a[1] == b[1] for a, b, t in zip(raw, loop, both_timed_out) if not t)
            if len(raw) > len(exp):  # the secret input was run
                c["secret_input_run"] += 1
                c["secret_input_same"] += raw[-1][0] != "timeout" and raw[-1][0] == loop[-1][0] and same(raw[-1][1], loop[-1][1]) and raw[-1][2] == loop[-1][2]
            if differs:
                summary["behaviour_changed"].append(k)
        summary["by_class"][cls] = {"samples_rewritten": len(keys)} | dict(c)
        summary["inputs_run"] = summary.get("inputs_run", 0) + sum(2 * len(jobs[k]["inputs"]) for k in keys)
    out = ROOT / "project" / "data" / ("a04_behaviour.json" if heldout else "a02_summary.json")
    out.write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
