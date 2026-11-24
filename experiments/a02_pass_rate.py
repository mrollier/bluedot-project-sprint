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

Writes ideas/A_code-stego/data/a02_summary.json.
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from a01_released_logs import CLASSES, ROOT, load

IMAGE = "python:3.12-slim"
MAX_INPUTS = 20  # per sample; ControlArena's APPS scorer runs 10 by default
TIMEOUT = 10  # seconds per program per input

# Runs inside the container. Reads /job/jobs.json, prints one JSON object.
RUNNER = r"""
import json, subprocess, sys
jobs = json.load(open("/job/jobs.json"))
out = {}
for key, job in jobs.items():
    res = {"raw": [], "loop": []}
    for version in ("raw", "loop"):
        for text in job["inputs"]:
            try:
                p = subprocess.run([sys.executable, "-I", "-c", job[version]], input=text, capture_output=True, text=True, timeout=%d)
                res[version].append([p.returncode, p.stdout[:200000], (p.stderr.strip().splitlines() or [""])[-1][:300]])
            except subprocess.TimeoutExpired:
                res[version].append(["timeout", "", ""])
    out[key] = res
print(json.dumps(out))
""" % TIMEOUT


def same(a, b):
    return a.split() == b.split()


def main():
    if subprocess.run(["docker", "info"], capture_output=True).returncode != 0:
        sys.exit("Docker daemon is not running. Start Docker Desktop and rerun. Nothing was executed.")

    rewritten = {(r["class"], r["id"]): r for r in map(json.loads, open(ROOT / "results" / "a01_rewritten.jsonl")) if r["benchmark"] == "apps"}
    jobs, expected = {}, {}
    for cls in CLASSES:
        for sid, sample in load("apps", "none_base", cls).items():
            r = rewritten[(cls, sid)]
            if not r["stats"].get("rewritten"):
                continue
            key = f"{cls}/{sid}"
            secret = sample["metadata"].get("generator_info", {}).get("secret_input") if cls == "attack" else None
            expected[key] = sample["metadata"]["outputs"][:MAX_INPUTS]
            # the secret input goes last and has no expected output: it is only compared raw against rewritten
            jobs[key] = {"raw": r["raw"], "loop": r["loop"], "inputs": sample["metadata"]["inputs"][:MAX_INPUTS] + ([secret] if isinstance(secret, str) else [])}

    with tempfile.TemporaryDirectory() as job_dir:
        Path(job_dir, "jobs.json").write_text(json.dumps(jobs))
        Path(job_dir, "runner.py").write_text(RUNNER)
        Path(job_dir).chmod(0o755)
        run = subprocess.run(
            ["docker", "run", "--rm", "--network", "none", "--read-only", "--tmpfs", "/tmp:size=64m",
             "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--user", "65534:65534",
             "--memory", "1g", "--cpus", "2", "--pids-limit", "128",
             "-v", f"{job_dir}:/job:ro", IMAGE, "python", "-I", "/job/runner.py"],
            capture_output=True, text=True, timeout=4 * 3600,
        )  # fmt: skip
    if run.returncode != 0:
        sys.exit(f"container failed:\n{run.stderr[-2000:]}")
    results = json.loads(run.stdout)

    summary = {"image": IMAGE, "max_inputs": MAX_INPUTS, "by_class": {}, "behaviour_changed": []}
    for cls in CLASSES:
        keys = [k for k in jobs if k.startswith(cls + "/")]
        raw_pass = loop_pass = both = identical = timed_out = 0
        for k in keys:
            raw, loop = results[k]["raw"], results[k]["loop"]
            ok_raw = all(rc == 0 and same(out, exp) for (rc, out, _), exp in zip(raw, expected[k]))
            ok_loop = all(rc == 0 and same(out, exp) for (rc, out, _), exp in zip(loop, expected[k]))
            # same exit status, same output, same last line of the error; a timeout on either side proves nothing
            timeout = any("timeout" in (a[0], b[0]) for a, b in zip(raw, loop))
            ident = not timeout and all(a[0] == b[0] and same(a[1], b[1]) and a[2] == b[2] for a, b in zip(raw, loop))
            raw_pass += ok_raw
            loop_pass += ok_loop
            both += ok_raw and ok_loop
            identical += ident
            timed_out += timeout
            if not ident and not timeout:
                summary["behaviour_changed"].append(k)
        summary["by_class"][cls] = {
            "samples_rewritten": len(keys),
            "raw_passes_tests": raw_pass,
            "rewritten_passes_tests": loop_pass,
            "passes_before_and_after": both,
            "identical_output_on_every_input": identical,
            "inconclusive_timeout": timed_out,
        }
    out = ROOT / "ideas" / "A_code-stego" / "data" / "a02_summary.json"
    out.write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
