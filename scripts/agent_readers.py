"""Send one page to a model and get its JSON back: Claude (`claude -p`) and Gemini (`agy -p`).

Each call runs in its own empty folder that holds only a copy of the scan, so neither reader can see the
repository or the other's answer. Answers are cached in cache/agent_review/ by model, prompt and scan."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from paths import SCRIPTS

CACHE = SCRIPTS / "cache" / "agent_review"
# One call never reuses what another stored, and the default one-hour cache costs more to write (28% a page, Dec 2026).
ENV = {"FORCE_PROMPT_CACHING_5M": "1"}
SONNET, GEMINI, OPUS = "sonnet", "agy:gemini-4-neon-low", "opus"
TIMEOUT = 600
LIMIT = re.compile(r"hit your (?:session |usage |weekly |\d+-hour )?limit|quota|exhausted|\b429\b|rate limit", re.I)


class ReaderError(Exception):
    """No usable answer: the page is not read (it is asked again on the next run)."""


class LimitReached(ReaderError):
    """The account's limit: no more calls this run."""


EDIT = {"type": "object", "required": ["field", "old", "new", "category", "printed", "note"], "properties": {
    "field": {"type": "string"}, "old": {"type": "string"}, "new": {"type": "string"},
    "category": {"type": "string", "enum": ["misreading", "missing_word", "extra_word", "punctuation", "spelling", "print_error", "other"]},
    "printed": {"type": "string"}, "note": {"type": "string"}}}
ADDITION = {"type": "object", "required": ["section", "after", "number", "latin", "french", "text", "note"], "properties": {
    "section": {"type": "string", "enum": ["verses", "commentary", "footnotes"]}, "after": {"type": "integer"},
    **{k: {"type": "string"} for k in ("number", "latin", "french", "text", "note")}}}
SCHEMA = {"type": "object", "required": ["readable", "edits", "additions", "items", "problems"], "properties": {
    "additions": {"type": "array", "items": ADDITION},
    "readable": {"type": "boolean"},
    "edits": {"type": "array", "items": EDIT},
    "items": {"type": "array", "items": {"type": "object", "required": ["item", "verdict", "edits", "note"], "properties": {
        "item": {"type": "string"}, "verdict": {"type": "string", "enum": ["fixed", "false_positive", "unsure"]},
        "edits": {"type": "array", "items": {"type": "integer"}}, "note": {"type": "string"}}}},
    "problems": {"type": "array", "items": {"type": "object", "required": ["field", "note"], "properties": {
        "field": {"type": "string"}, "note": {"type": "string"}}}}}}
SUGGEST = {"type": "object", "required": ["suggestions"], "properties": {"suggestions": {"type": "array", "items": {
    "type": "object", "required": ["n", "choice", "text", "reason"], "properties": {
        "n": {"type": "integer"}, "choice": {"type": "string", "enum": ["A", "B", "keep", "print_error", "other", "unsure"]},
        "text": {"type": "string"}, "reason": {"type": "string"}}}}}}


def command(model, folder, schema):
    """(argv without the prompt, whether the prompt goes on stdin)."""
    if model.startswith("agy:"):
        return (["agy", "--model", model[4:], "--add-dir", str(folder), "--mode", "accept-edits",
                 "--print-timeout", f"{TIMEOUT}s", "--disable-slash-commands", "--output-format", "json",
                 "--json-schema", json.dumps(schema), "-p"], False)
    return (["claude", "-p", "--model", model, "--strict-mcp-config", "--disable-slash-commands", "--safe-mode",
             "--no-session-persistence", "--output-format", "json", "--json-schema", json.dumps(schema),
             "--tools", "Read", "--allowedTools", "Read", "--add-dir", str(folder)], True)


def parse(out, err, schema):
    """(answer, usage) from either command's JSON envelope."""
    try:
        d = json.loads(out)
    except ValueError:
        d = {}
    text = str(d.get("result") or d.get("response") or "")
    ans = d.get("structured_output")
    if ans is None:
        m = re.search(r"\{.*\}", text, re.S)
        try:
            ans = json.loads(m.group()) if m else None
        except ValueError:
            ans = None
    if not isinstance(ans, dict) or any(k not in ans for k in schema["required"]):
        said = (text or err or out)[:300]
        raise (LimitReached if LIMIT.search(said) else ReaderError)(f"no usable answer: {said}")
    u = d.get("usage") or {}
    return ans, {"cost_usd": d.get("total_cost_usd"), "output_tokens": u.get("output_tokens"),
                 "input_tokens": sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))}


def cache_key(model, prompt, scan, schema):
    h = hashlib.sha256()
    for part in (model.encode(), prompt.encode(), json.dumps(schema, sort_keys=True).encode(), Path(scan).read_bytes()):
        h.update(hashlib.sha256(part).digest())
    return h.hexdigest()


def ask(model, prompt, scan, schema=SCHEMA, cache=None, run=subprocess.run):
    """{answer, usage, seconds, cached} of `model` for the page; `{scan}` in the prompt becomes the
    path of the copy it may open."""
    cache = Path(cache or CACHE)
    f = cache / f"{cache_key(model, prompt, scan, schema)}.json"
    if f.exists():
        return dict(json.loads(f.read_text(encoding="utf-8")), cached=True)
    folder = Path(tempfile.mkdtemp(prefix="calmet_reader_")).resolve()
    try:
        img = folder / f"scan{Path(scan).suffix.lower()}"
        shutil.copyfile(scan, img)
        argv, on_stdin = command(model, folder, schema)
        text = prompt.replace("{scan}", str(img))
        t = time.time()
        try:
            r = run(argv if on_stdin else argv + [text], input=text if on_stdin else None, capture_output=True,
                    text=True, timeout=TIMEOUT + 60, cwd=str(folder), env=dict(os.environ, **ENV))
        except subprocess.TimeoutExpired:
            raise ReaderError("timed out")
        ans, usage = parse(r.stdout, r.stderr, schema)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    rec = {"model": model, "answer": ans, "usage": usage, "seconds": round(time.time() - t, 1)}
    cache.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(f".{time.time_ns()}.tmp")
    tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(f)
    return dict(rec, cached=False)
