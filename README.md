# Verdict Council for Claude Code

A four-agent decision council: **Believer**, **Skeptic**, **Investor** and **Judge**.
Give it an idea or decision; it argues both sides, checks the money, and returns a verdict
with the biggest risk and the three cheapest tests to run next.

## Install
**As a plugin (recommended):** the plugin lives in the [`plugin/`](plugin/) folder.
- In Claude Code: `/plugin marketplace add 13manmayarai-hash/agent-council`, then `/plugin install verdict-council@verdict-council`
- From the plugin directory on claude.ai, once it's listed, add **Verdict Council**.
- Or load it locally in Claude Code with `claude --plugin-dir ./plugin`.

As a plugin, the command is `/verdict-council:council` and the members are `verdict-council:believer` and so on.

**Copying the files:** copy `plugin/agents/` and `plugin/skills/` into the `.claude/` folder of any repo,
or into `~/.claude/` to use it in every project. The command is then `/council`. This repo's own
`.claude/agents` and `.claude/skills` are links to `plugin/`, so `/council` works in this repo too.

## Use
```
/council Should I launch QuickCart in Siliguri with 10 small grocery vendors, cash on delivery only, ₹25 delivery fee?
```
or put a longer brief in a file and run `/council briefs/quickcart.md`.
Add `--quick` or `--deep` first to choose the council level yourself (see below).

Each session ends with a `tests.md`: the three tests with finish dates and continue/stop numbers, plus a ready-to-use
draft for the first one. Fill in the Result lines and run `/council revisit <session folder>`, or type the results in:
```
/council revisit council/2026-10-09-tracegate-mvp Scanned 5 teams' PRs: 2 had broken-but-merged agent PRs; 1 team agreed to a paid pilot.
```
This runs a fresh council on the original brief plus your new results, saves it in a new folder, and the Judge says what changed.

## Where it runs
In Claude Code and Cowork, the council uses four separate agents. In Claude chat, plugin agents don't load,
so it switches to **chat mode**: one model plays every seat in turn and the verdict notes it.

## How it runs
0. **Setup:** the council picks a level (see below) and checks that web search and opening web pages work.
   If they don't, it tells you, and the verdict carries an evidence warning.
1. **Round 1:** Believer, Skeptic and Investor answer the brief in parallel, without seeing each other.
2. **Round 2:** each sees the other two and replies once, conceding where proven wrong.
3. **Verdict:** the Judge spot-checks up to 5 cited sources, weighs the evidence (not the majority) and rules GO / GO WITH CONDITIONS / TEST FIRST / NO-GO.
   - **TEST FIRST** means nothing known kills the idea but the deciding facts are missing; run the tests before committing more.
   - **NO-GO** means a known blocker, such as numbers that don't work at sourced rates.

Everything is saved to `council/<date>-<slug>/` (brief, run settings, six arguments, verdict, test plan), so you can review or rerun later.
Each run gets its own new folder. Sessions keep your own words and figures, so in a shared or public repo,
add `council/` to `.gitignore` unless you want them published.

## Council levels
Before Round 1 the council picks a level, which decides the model each member runs on. It weighs the money at risk,
how hard the decision is to undo, and how much real evidence the brief has, then tells you which level it picked.

| Member | Quick | Standard | Deep |
|---|---|---|---|
| Believer | Haiku | Sonnet | Opus |
| Skeptic | Haiku | Sonnet | Opus |
| Investor | Sonnet | Opus | Opus |
| Judge | Opus | Opus | Opus |

The Judge is set to Opus at every level. If a model isn't available in your session, that member runs on your
session's model instead, and the council tells you. To choose the level yourself, put a flag first:
`--quick` for a cheap first look, `--deep` for a big or hard-to-undo decision.

## Rules every agent follows
- Every claim is tagged **[Fact]** (with source), **[Assumption]** or **[Guess]**. No invented numbers.
- Skeptic must give a cheap test for each risk. Investor must show arithmetic.
- Judge does no new research. It opens only the sources members cited, and marks unsupported claims as unsupported.

## Better results
- Put real data in the brief: prices, costs, how many vendors/customers you've talked to, location.
  The council can only weigh what exists — a thin brief gets a cautious verdict.
- Believer, Skeptic and Investor use web search to check facts; results depend on what's publicly findable.
- Each run makes seven subagent calls, so it uses noticeably more of your usage than a normal message.
  `--quick` uses less; `--deep` uses the most.

## Benchmark
[`benchmark/`](benchmark/) runs the council on six invented decisions with provable answers, next to a single plain
prompt. In the first fair run both got all six right, and the council cost about 13 times as much. See its README for the
method and limits.

## License
MIT. See [LICENSE](LICENSE).

## Changelog
See [plugin/CHANGELOG.md](plugin/CHANGELOG.md).
