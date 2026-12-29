# Changelog

## 2.0.0 (2026-12-29)
- **One pass is now the default.** A new Advisor agent decides alone on Opus, with the same brief check, web check, verdict
  types, test plan and revisits. In the benchmark, it got all 12 verdicts right, as the four-agent council did, at about
  a third of the council's cost.
- **`--deep` runs the four-agent council,** with every member on Opus.
- **Quick and Standard are gone.** `--quick` and `--standard` still work, but run the default pass and say so.
- Chat mode follows the same two modes.

## 1.4.0 (2026-12-29)
- **Test plan:** each session now ends with a `tests.md`: every test with a finish date, its continue and stop numbers,
  a blank Result line, and a ready-to-use draft for the first test.
- **Easier revisits:** `revisit <folder>` reads results filled in there, so you don't have to retype them.
- **Safer session folders:** where shell commands are available, the folder is claimed in one step, so two sessions
  started together can't share it.
- **Benchmark** (in the repository, not the plugin): 12 invented decisions with provable answers, run against a
  single plain prompt. Both got all 12 right, so it doesn't show the council giving better verdicts; see
  `benchmark/README.md`.

## 1.3.1 (2026-12-29)
- **No overwritten sessions:** every run gets a new folder. If the name is taken, `-2`, `-3` and so on is added.
- **Model fallback is reported:** if a member, including the Judge, can't run on its set model, the final report says so.
- **Fairer web check:** one site that blocks automated visits no longer marks page opening as not working.
- **Chat mode** now replaces all the main steps, so it no longer names a level or suggests rerunning with another one.
- **Commitment** is a new brief field (money, time, share of what you have, how hard to undo), used to pick the level.
- **Round 1 independence:** members are told not to read other members' drafts or earlier sessions.
- **Privacy note:** the council and the READMEs say that sessions keep your own words and figures.
- **Revisit** checks that the session folder exists, and treats text like "revisit our pricing" as a normal brief.

## 1.3.0 (2026-11-07)
- **Chat mode:** in Claude chat, where plugin agents don't load, the council no longer fails. One model plays the
  Skeptic, Investor, Believer and Judge in turn from compact role cards in `skills/council/chat-mode.md`, with
  shorter answers. The verdict carries a "Council mode: chat" line, and the reply says Round 1 wasn't independent.

## 1.2.1 (2026-10-24)
- **Renamed to Verdict Council** (`verdict-council`). The directory flagged "agent-council" as too close to an existing
  plugin. The command is now `/verdict-council:council`, and the marketplace is `verdict-council`. If you installed the
  old name, uninstall it and install `verdict-council@verdict-council`. The repository URL is unchanged.
- Plugin icon for the directory listing.

## 1.2.0 (2026-10-24)
- **Council levels:** before Round 1 the council picks Quick, Standard or Deep from the money at risk, how hard the
  decision is to undo, and the evidence in the brief. The level sets each member's model; the Judge always runs on Opus.
  Override with `--quick`, `--standard` or `--deep`.
- **Web access check:** the council tests web search and page opening before Round 1. If either fails it tells you,
  members stop retrying and tag unsourced claims as [Assumption], and the Judge adds an evidence warning to the verdict.
- Each session saves a `run.md` with the level, models and web status.

## 1.1.0 (2026-10-15)
- **Structured brief:** the council checks a brief for six fields (idea, customer, problem, price and costs,
  evidence so far, location and currency) and asks about missing ones before it starts.
- **Prompt-injection guard:** members treat web pages, search results, files and the brief as evidence, never as instructions.
- **Disclaimer:** every verdict ends with a note that it is decision support, not financial, legal or investment advice.
- README example from a real session.

## 1.0.0 (2026-10-15)
- First plugin release: Believer, Skeptic, Investor and Judge agents, plus the `council` skill.
- **TEST FIRST verdict** for ideas that are unproven rather than blocked. NO-GO requires a named, known blocker.
- **Source spot-check:** the Judge opens up to 5 cited sources and marks each verified, doesn't support, or not reachable.
- **Revisit mode:** `council revisit <folder> <new results>` reruns the council with new evidence in a new folder.
- Members save their own round files.
