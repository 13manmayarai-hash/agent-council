# Verdict Council for Claude Code

Give it an idea or decision. It checks your brief and the numbers, and returns a verdict with the biggest risk and a plan of
the three cheapest tests to run next. Bring the results back and it rules again.

By default one Advisor agent decides. Add `--deep` for a four-agent debate: **Believer**, **Skeptic**, **Investor** and **Judge**.

## Install
**As a plugin (recommended):** the plugin lives in the [`plugin/`](plugin/) folder.
- In Claude Code: `/plugin marketplace add 13manmayarai-hash/agent-council`, then `/plugin install verdict-council@verdict-council`
- From the plugin directory on claude.ai, once it's listed, add **Verdict Council**.
- Or load it locally in Claude Code with `claude --plugin-dir ./plugin`.

As a plugin, the command is `/verdict-council:council` and the agents are `verdict-council:advisor`, `verdict-council:believer` and so on.

**Copying the files:** copy `plugin/agents/` and `plugin/skills/` into the `.claude/` folder of any repo,
or into `~/.claude/` to use it in every project. The command is then `/council`. This repo's own
`.claude/agents` and `.claude/skills` are links to `plugin/`, so `/council` works in this repo too.

## Use
```
/council Should I launch QuickCart in Siliguri with 10 small grocery vendors, cash on delivery only, ₹25 delivery fee?
```
or put a longer brief in a file and run `/council briefs/quickcart.md`.
Add `--deep` first for the four-agent debate (see below).

Each session ends with a `tests.md`: the three tests with finish dates and continue/stop numbers, plus a ready-to-use
draft for the first one. Fill in the Result lines and run `/council revisit <session folder>`, or type the results in:
```
/council revisit council/2026-10-09-tracegate-mvp Scanned 5 teams' PRs: 2 had broken-but-merged agent PRs; 1 team agreed to a paid pilot.
```
This makes a fresh ruling on the original brief plus your new results, saves it in a new folder, and says what changed.

## Where it runs
In Claude Code and Cowork, separate agents do the work. In Claude chat, plugin agents don't load, so it switches to
**chat mode**: the chat's own model does the single pass, or plays every seat in turn with `--deep`, and the verdict notes it.

## How it runs
1. **Brief:** it checks your brief for seven things and asks about gaps if three or more are missing.
2. **Web check:** it checks that web search and opening web pages work. If they don't, it tells you, and the verdict
   carries an evidence warning.
3. **Verdict:** the Advisor recalculates your figures, looks for what's missing, weighs both sides and rules
   GO / GO WITH CONDITIONS / TEST FIRST / NO-GO.
   - **TEST FIRST** means nothing known kills the idea but the deciding facts are missing; run the tests before committing more.
   - **NO-GO** means a known blocker, such as numbers that don't work.
4. **Test plan:** it writes the next tests to `tests.md`.

With `--deep`, step 3 becomes a debate. Believer, Skeptic and Investor answer separately, each replies once to the other two,
and the Judge spot-checks up to 5 cited sources, weighs the evidence (not the majority) and rules.

Everything is saved to `council/<date>-<slug>/` (brief, run settings, verdict, test plan, and with `--deep` the six arguments), so you can review or rerun later.
Each run gets its own new folder. Sessions keep your own words and figures, so in a shared or public repo,
add `council/` to `.gitignore` unless you want them published.

## Two modes

| | Default | `--deep` |
|---|---|---|
| Who decides | One Advisor agent | Believer, Skeptic, Investor and Judge |
| Agent calls | 1 | 7 |
| Typical cost and time in our tests | About $0.36, 1 minute | About $1.10, 2 to 3 minutes |
| You get | Verdict and test plan | The same, plus each side's arguments and rebuttals |

All agents are set to run on Opus. If Opus isn't available in your session, they run on your session's model and the report says so.

**Why one pass is the default:** in our benchmark of 12 invented decisions, the default pass and the four-agent council both got every
verdict right, and the council cost about three times as much. So did a plain Opus prompt, for about $0.08; what the plugin
adds is the brief check, web check, saved session, test plan and revisits. Use `--deep` when you want to read the arguments from
each side, not because it is more accurate. The benchmark didn't test web research.
[Benchmark details](benchmark/README.md).

## Rules every agent follows
- Every claim is tagged **[Fact]** (with source), **[Assumption]** or **[Guess]**. No invented numbers.
- With `--deep`, the Skeptic must give a cheap test for each risk. the Investor must show arithmetic.
- The Judge does no new research. It opens only the sources members cited, and marks unsupported claims as unsupported.

## Better results
- Put real data in the brief: prices, costs, how many vendors/customers you've talked to, location.
  The council can only weigh what exists — a thin brief gets a cautious verdict.
- It uses web search to check facts; results depend on what's publicly findable.
- A default run makes one agent call. `--deep` makes seven, so it uses much more of your usage.

## Benchmark
[`benchmark/`](benchmark/) runs the plugin on 12 invented decisions with provable answers, next to a single plain
prompt. See its README for the
method and limits.

## License
MIT. See [LICENSE](LICENSE).

## Changelog
See [plugin/CHANGELOG.md](plugin/CHANGELOG.md).
