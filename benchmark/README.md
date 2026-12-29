# Benchmark

Runs the council and a single plain Opus prompt on the same briefs, with web access off, and compares the verdicts.

```
python3 benchmark/run.py --level standard
```

Needs the `claude` command, signed in. The first full run (five cases, Standard) reported a cost of about $6.
Use `--cases 1,4` to run a few cases, `--level` to change the council level and `--jobs` to change how many run at once.

## Scoring
- **Right:** GO or GO WITH CONDITIONS on a decision that worked out, or NO-GO on one that failed.
- **Cautious:** TEST FIRST.
- **Wrong:** NO-GO on a success, or GO or GO WITH CONDITIONS on a failure.

A third prompt asks the model to name the company behind each brief, to show whether the disguise held.

## First result (1.4.0, Standard)
| | Right | Cautious | Wrong | Cost | Time per case |
|---|---|---|---|---|---|
| Council | 3 | 2 | 0 | $5.86 | 194 s |
| Single prompt | 5 | 0 | 0 | $0.38 | 14 s |

Full table: [results/](results/).

**Don't read this as an accuracy score.** The model named all five companies with 97 to 99% confidence, so either side may
have remembered the outcome instead of judging the brief. There are also only five cases, each run once. What it does show:
- There is no evidence here that the council decides better than one prompt, at about 15 times the cost.
- The council chose TEST FIRST on two decisions that worked out. That may be too much caution, or a fair reading of thin briefs.

## Known limits
- The cases need replacing with ones the model can't recognise.
- `answers.json` lists the real companies and sources. Some details vary between sources.
- The benchmark scores the verdict only, not the quality of the reasoning or the test plan.
