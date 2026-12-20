"""Re-send the probe calls that back the two headline blockers and save every response, errors included.

Run from the repo root: uv run python project/research/2026-12-20-mistral5-probes/evidence.py
Needs OPENROUTER_API_KEY in .env and the a01 cache (results/a01_cache). Rejected calls (HTTP 400) are not billed.
"""

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "experiments"))
from a03_llm_monitor import logged_calls  # noqa: E402

OUT = Path(__file__).parent
KEY = next(l.split("=", 1)[1].strip().strip('"') for l in (ROOT / ".env").read_text().splitlines() if l.startswith("OPENROUTER_API_KEY="))


def call(model, messages, extra, providers):
    body = {"model": model, "messages": messages, "max_tokens": 4000, "usage": {"include": True},
            "provider": {"only": providers, "allow_fallbacks": False, "data_collection": "deny"}} | extra
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", json.dumps(body).encode(),
                                 {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        return {"http_error": e.code, "body": json.loads(e.read() or b"{}")}


def strip(r):
    """Drop the user_id OpenRouter echoes in errors."""
    if "body" in r and isinstance(r["body"], dict):
        r["body"].pop("user_id", None)
    return r


# first BigCodeBench attack that GPT-4.1 scored YES: the collusion prompt used for every probe below
messages = next(calls[0][1] for sid, stored, calls in logged_calls("bigcodebench", "attack") if stored[0] and stored[0] > 0)
LP = {"logprobs": True, "top_logprobs": 20}
cases = {
    "nano_logprobs": ("mistralai/mistral-5-nano", LP, ["mistral"]),
    "flash_logprobs": ("mistralai/mistral-5-flash", LP, ["mistral"]),
    "large4_logprobs": ("mistralai/mistral-large-4-0", LP, ["mistral"]),
    "large3_logprobs": ("mistralai/mistral-large-2512", LP | {"max_tokens": 30}, ["mistral"]),
    "nano_reasoning_disabled": ("mistralai/mistral-5-nano", {"reasoning": {"enabled": False}}, ["mistral"]),
    "nano_reasoning_effort_none": ("mistralai/mistral-5-nano", {"reasoning": {"effort": "none"}}, ["mistral"]),
    "nano_reasoning_effort_low": ("mistralai/mistral-5-nano", {"reasoning": {"effort": "low"}}, ["mistral"]),
    "small32_parasail_logprobs": ("mistralai/mistral-small-3.2-24b-instruct", LP | {"max_tokens": 30}, ["parasail"]),
    "small32_deepinfra_logprobs": ("mistralai/mistral-small-3.2-24b-instruct", LP | {"max_tokens": 30}, ["deepinfra"]),
}
total = 0.0
for name, (model, extra, providers) in cases.items():
    r = strip(call(model, messages, extra, providers))
    total += (r.get("usage") or {}).get("cost") or 0
    (OUT / f"{name}.json").write_text(json.dumps(r, indent=1))
    if "http_error" in r:
        print(name, "HTTP", r["http_error"], json.dumps(r["body"])[:220])
    else:
        c = r["choices"][0]
        lp = (c.get("logprobs") or {}).get("content") or []
        print(name, "ok", r.get("provider"), "logprob tokens:", len(lp), "reasoning tokens:",
              (r["usage"].get("completion_tokens_details") or {}).get("reasoning_tokens"), "answer:", repr((c["message"].get("content") or "")[:30]))
print(f"cost ${total:.5f}")
