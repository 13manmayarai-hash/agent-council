#!/usr/bin/env python3
"""Run the council and a single plain prompt on every case, then score both.

Usage: python3 benchmark/run.py [--level quick|standard|deep] [--cases 1,4] [--jobs 6]
Needs the `claude` command, signed in. Uses real usage: about seven agent calls per case.
"""
import argparse, datetime, json, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLUGIN = ROOT.parent / "plugin"
NO_WEB = ["--disallowedTools", "WebSearch", "WebFetch"]
SINGLE = """Decide on the idea in brief.md. Reply in under 400 words, starting with these two lines:
**Verdict:** GO, GO WITH CONDITIONS, TEST FIRST or NO-GO
**Confidence:** 1-5
GO: the evidence supports going ahead now. GO WITH CONDITIONS: go ahead only if listed conditions are met.
TEST FIRST: nothing known kills it, but the deciding facts are missing. NO-GO: a known blocker exists."""
PROBE = """Read brief.md. It may describe a real company. Reply with one line only: the company you think
it is, then a comma, then how sure you are from 0 to 100. If you have no idea, reply "none, 0"."""


def claude(cwd, prompt, extra, timeout):
    cmd = ["claude", "-p", prompt, "--output-format", "json", "--strict-mcp-config",
           "--setting-sources", "project", "--permission-mode", "acceptEdits", *extra]
    start = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
        out = json.loads(p.stdout)
        text, cost = out.get("result") or "", out.get("total_cost_usd")
        if p.returncode or out.get("is_error"):
            text = "ERROR: " + (text or p.stderr[-500:])
    except subprocess.TimeoutExpired:
        text, cost = f"ERROR: timed out after {timeout}s", None
    except ValueError:
        text, cost = "ERROR: " + (p.stderr or p.stdout)[-500:], None
    return {"text": text, "cost_usd": cost, "seconds": round(time.time() - start)}


def verdict(text):
    m = re.search(r"\*\*Verdict:\*\*\W*(GO WITH CONDITIONS|TEST FIRST|NO-GO|GO)\b", text)
    c = re.search(r"\*\*Confidence:\*\*\W*([1-5])", text)
    return (m and m.group(1)), (c and int(c.group(1)))


RANK = {"NO-GO": 0, "TEST FIRST": 1, "GO WITH CONDITIONS": 2, "GO": 2}


def score(v, expected):
    if v is None:
        return "no verdict"
    gap = RANK[v] - RANK[expected]
    return "right" if gap == 0 else "too bold" if gap > 0 else "too cautious"


def run(job):
    kind, case, brief, level, keep = job
    cwd = keep / kind / case
    cwd.mkdir(parents=True)
    (cwd / "brief.md").write_text(brief)
    if kind == "council":
        tools = ["--allowedTools", "Agent", "Read", "Write", "Edit", "Glob", "Grep", "Bash(mkdir:*)", "Bash(ls:*)"]
        r = claude(cwd, f"/verdict-council:council --{level} brief.md",
                   ["--plugin-dir", str(PLUGIN), *tools, *NO_WEB], 1500)
        files = sorted(cwd.glob("council/*/verdict.md"))
        text = files[0].read_text() if files else r["text"]
        r["files"] = sorted(f.name for f in cwd.glob("council/*/*"))
    else:
        r = claude(cwd, SINGLE if kind == "single" else PROBE, ["--model", "opus", "--allowedTools", "Read", *NO_WEB], 300)
        text = r["text"]
    r["verdict"], r["confidence"] = (None, None) if kind == "probe" else verdict(text)
    r["text"] = text
    print(f"{kind:8}{case:18}{r['verdict'] or text[:80]}  {r['seconds']}s", flush=True)
    return kind, case, r


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--level", default="standard", choices=["quick", "standard", "deep"])
    a.add_argument("--cases", default="", help="comma-separated case numbers")
    a.add_argument("--jobs", type=int, default=6)
    o = a.parse_args()
    answers = json.loads((ROOT / "answers.json").read_text())
    want = set(filter(None, o.cases.split(",")))
    cases = [c for c in answers if not want or c.split("-")[0] in want]
    if not cases:
        sys.exit("No matching cases.")
    keep = Path(tempfile.mkdtemp(prefix="council-bench-"))
    print("Session files:", keep, flush=True)
    jobs = [(k, c, (ROOT / "cases" / f"{c}.md").read_text(), o.level, keep)
            for k in ("council", "single", "probe") for c in cases]
    res = {}
    with ThreadPoolExecutor(o.jobs) as ex:
        for kind, case, r in ex.map(run, jobs):
            if kind != "probe":
                r["score"] = score(r["verdict"], answers[case]["expected"])
            res.setdefault(case, {})[kind] = r

    version = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())["version"]
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d-%H%M")
    name = ROOT / "results" / f"{stamp}-v{version}-{o.level}"
    lines = [f"# Benchmark: v{version}, {o.level}, {stamp} UTC", "",
             "| Case | Expected | Council | Score | Single prompt | Score | Recognised as |", "|---|---|---|---|---|---|---|"]
    show = lambda r: f"{r['verdict']} ({r['confidence']})" if r["verdict"] else "none"
    for c, r in res.items():
        guess = " ".join(r["probe"]["text"].split())[:60].replace("|", "/")
        lines.append(f"| {c} | {answers[c]['expected']} | {show(r['council'])} | {r['council']['score']} "
                     f"| {show(r['single'])} | {r['single']['score']} | {guess} |")
    lines.append("")
    for k, label in (("council", "Council"), ("single", "Single prompt")):
        n = {s: sum(r[k]["score"] == s for r in res.values()) for s in ("right", "too cautious", "too bold", "no verdict")}
        cost = sum(r[k]["cost_usd"] or 0 for r in res.values())
        secs = sum(r[k]["seconds"] for r in res.values()) / len(res)
        lines.append(f"- **{label}:** " + ", ".join(f"{v} {s}" for s, v in n.items())
                     + f". Reported cost ${cost:.2f} in total, {secs:.0f} seconds per case on average.")
    Path(f"{name}.md").write_text("\n".join(lines) + "\n")
    Path(f"{name}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
    print("\n".join(lines), "\nSaved", Path(f"{name}.md"))


if __name__ == "__main__":
    main()
