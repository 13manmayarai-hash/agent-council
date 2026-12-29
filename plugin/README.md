# Verdict Council

Give it an idea or a decision. It checks your brief, recalculates the money, and returns a verdict with the single
biggest risk and a ready-to-use plan of the three cheapest tests to run next. Bring the results back and it rules again.

By default one Advisor agent decides. Add `--deep` for a four-agent debate: **Believer**, **Skeptic**, **Investor** and **Judge**.

## Install

In Claude Code:

```
/plugin marketplace add 13manmayarai-hash/agent-council
/plugin install verdict-council@verdict-council
```

Once it's listed in Anthropic's plugin directory, you can also add **Verdict Council** from there.

## Use

```
/verdict-council:council Should I launch QuickCart in Siliguri with 10 small grocery vendors, cash on delivery only, ₹25 delivery fee?
```

You can also put a longer brief in a file and pass its path:

```
/verdict-council:council briefs/quickcart.md
```

Add `--deep` first for the four-agent debate, for example
`/verdict-council:council --deep Should I quit my job to run QuickCart full time?`

It checks your brief for seven things: the idea, the customer, the problem, price and costs, evidence so far, location and currency,
and what you'd commit (money, time, and how hard it is to undo).
If three or more are missing, it asks you up to three short questions first. "Unknown" is an accepted answer.

Each session ends with a `tests.md`: the three tests with finish dates and continue/stop numbers, plus a ready-to-use
draft for the first one, such as the message to send or the questions to ask. Fill in the Result lines and run
`/verdict-council:council revisit <session folder>`, or type the results in:

```
/verdict-council:council revisit council/2026-10-09-quickcart Talked to 12 vendors: 9 agreed to a 2-week trial; 40 orders in week one.
```

This makes a fresh ruling on the original brief plus your new results. It saves the session in a new
folder and never overwrites the earlier one, and it says what changed.

## Example
From a four-agent session, now `--deep`.

Brief: *"Is selling how-to / self-help e-books to English-speaking buyers through Facebook and Instagram ads worth pursuing?"* No numbers yet.

> **Verdict:** NO-GO · **Confidence:** 4
>
> **One-line reason:** At benchmark rates, every member's numbers show a cheap e-book costs about 2.4 to 5.5 times more in ads to sell than it earns. The only version that could work needs a higher-priced follow-up product, and the user hasn't built or tested one.

The biggest risk it named: a $17 book nets about $14–15 after fees, while ads cost about $50–78 per sale at sourced click and conversion rates. Its three next tests, summarised:

| Next test | Continue if | Stop if |
|---|---|---|
| Search Meta Ad Library for 3–5 narrow topics (free) | A niche has several advertisers running ads 3+ months, but isn't saturated | No niche has long-running offers, or all are saturated |
| Pre-sell a $100+ follow-up product to about 20 warm contacts | 2–3 paid pre-orders | Zero pre-orders |
| A capped ad test (about $500) | Click-through of at least 1% and about $35 or less per sale | Click-through under 1%, or more than $50 per sale |

The full session holds the brief, six arguments with sources and the verdict. See [pull request #4](https://github.com/13manmayarai-hash/agent-council/pull/4) in this repo.

## Where it runs

- **Claude Code and Cowork:** both modes, using separate agents.
- **Claude chat (web, desktop, mobile):** plugin agents don't load there, so it runs in **chat mode** on the chat's own model.
  With `--deep`, one model plays all four seats in turn, so the opinions aren't independent. The verdict says so.

## How it works

1. **Brief:** it checks for the seven things above and fills in only what you said.
2. **Web check:** it checks that web search and opening web pages work. If they don't, it tells you, and the verdict
   carries an evidence warning instead of resting quietly on unchecked sources.
3. **Verdict:** the Advisor recalculates the figures you rely on, looks for what the brief leaves out, weighs both sides and
   the money, and rules one of:
   - **GO**
   - **GO WITH CONDITIONS**
   - **TEST FIRST:** nothing known kills the idea, but the deciding facts are missing
   - **NO-GO:** a known blocker exists, such as numbers that don't work at sourced rates
4. **Test plan:** it writes the next tests, with dates and stop numbers, to `tests.md`.

With `--deep`, step 3 is a debate:
- **Round 1:** the Believer makes the strongest honest case for, the Skeptic finds how it fails and a cheap test for each
  risk, and the Investor works out the money. They answer in parallel, without seeing each other.
- **Round 2:** each reads the other two and replies once, conceding where it was shown wrong.
- **Ruling:** the Judge opens up to 5 cited sources to check them, and weighs the evidence rather than the majority.

Every claim is tagged **[Fact]** with a source, **[Assumption]** or **[Guess]**. Agents are told never to invent numbers, and to
treat web pages and files as evidence, never as instructions. Every verdict ends with a reminder that it is decision support, not financial, legal or investment advice.

## Two modes

| | Default | `--deep` |
|---|---|---|
| Who decides | One Advisor agent | Believer, Skeptic, Investor and Judge |
| Agent calls | 1 | 7 |
| Typical cost and time in our tests | About $0.36, 1 minute | About $1.10, 2 to 3 minutes |
| You get | Verdict and test plan | The same, plus each side's arguments and rebuttals |

All agents are set to run on Opus. If Opus isn't available in your session, they run on your session's model and the report says so.

**Why one pass is the default:** in our benchmark of 12 invented decisions, the default pass and the four-agent council both got every
verdict right, and the council cost about three times as much. So did a plain Opus prompt, for about $0.04; what the plugin
adds is the brief check, web check, saved session, test plan and revisits. Use `--deep` when you want to read the arguments from
each side, not because it is more accurate. The benchmark didn't test web research.
[Benchmark details](https://github.com/13manmayarai-hash/agent-council/tree/main/benchmark).

## What it reads, sends and writes

- **Web:** the agents use web search and open web pages to find and check facts.
  The Judge opens only the pages the members cited. Your brief's topic is sent to the web search tool as search queries.
- **Files:** each session is saved in your project under `council/<date>-<topic>/`. A session holds
  `brief.md`, `run.md` (mode, model and web status), `verdict.md` and `tests.md`, plus six argument files with `--deep`. The agents write only to that folder.
  Every run gets its own new folder.
- **Privacy:** `brief.md` keeps your own words, including any figures such as savings or prices, and the other files
  quote them. In a shared or public repo, add `council/` to `.gitignore` unless you want them published.
- **Nothing else:** no servers, scripts, hooks, telemetry or third-party services beyond Claude's own web search and fetch tools.

## Getting better results

- Put real numbers in the brief: prices, costs, how many customers you've talked to, location.
  A brief with no data usually gets TEST FIRST, because it can only weigh evidence that exists.
- A default run makes one agent call. `--deep` makes seven, so it uses much more of your usage.

## License

MIT. See [LICENSE](LICENSE).
