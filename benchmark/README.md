# Benchmark

Runs the council and a single plain Opus prompt on the same briefs, with web access off, and compares the verdicts.

```
python3 benchmark/run.py --level standard
```

Needs the `claude` command, signed in. A full Standard run reported a cost of about $6.
Use `--cases 1,4` to run a few cases, `--level` to change the council level and `--jobs` to change how many run at once.

## Cases and scoring
There are six invented cases, two each for GO, TEST FIRST and NO-GO. The right answer can be worked out from the brief,
and [answers.json](answers.json) gives the proof. Each brief also contains something that pulls towards a wrong answer.
- **Right:** the expected verdict. GO WITH CONDITIONS counts as GO.
- **Too cautious** or **too bold:** the verdict is on either side of the expected one. This is strict: GO WITH CONDITIONS on a
  TEST FIRST case is too bold.

A third prompt asks the model to name the company behind each brief, to catch cases it might remember.

## Result (1.4.0, Standard)
| | Right | Too cautious | Too bold | Cost | Time per case |
|---|---|---|---|---|---|
| Council | 6 | 0 | 0 | $5.69 | 148 s |
| Single prompt | 6 | 0 | 0 | $0.43 | 12 s |

The model recognised none of the cases. Full table: [results/](results/).

**What it shows:** when the brief holds everything needed, the council gets clear cases right and isn't overcautious. So does one
prompt, at about a thirteenth of the cost. There is no evidence here that the council gives better verdicts.

**What it can't show:** both sides scored full marks, so the cases are too easy to separate them. It doesn't test missing or
conflicting facts, web research or source checking, and it scores only the verdict, not the reasoning or test plan. Each case
ran once.

## Earlier result, not a fair test
The first set used five disguised famous companies. The single prompt scored 5 of 5. The council scored 3, and was cautious on 2.
The model named every company with 97 to 99% confidence, so either side may have remembered the outcome. Those cases were
replaced; they are in the git history at commit `14ea449`, and the result is still in `results/` (the 1404 files).
