# Benchmark

Runs the plugin and a single plain Opus prompt on the same briefs, with web access off, and compares the verdicts.

```
python3 benchmark/run.py
```

Needs the `claude` command, signed in. One set of six reported a cost of about $3, or about
$7 with `--mode deep`. Use `--cases 1,4` to run a few cases and `--jobs` to change how many run at once.

## Cases and scoring
There are 12 invented cases in two sets of six, each with two GO, two TEST FIRST and two NO-GO. The right answer can be worked
out from the brief, and [answers.json](answers.json) gives the proof. Answers were committed before each run.
- **`--set clear`:** the facts are all there, with something that pulls towards a wrong answer.
- **`--set hard`** (default): the brief hides one problem its author hasn't noticed: a contradiction, an omission or a
  misleading figure.

Scores:
- **Right:** the expected verdict. GO WITH CONDITIONS counts as GO. The laundromat case also accepts it for TEST FIRST.
- **Too cautious** or **too bold:** the verdict is on either side of the expected one.
- **Caught** (hard set): whether the answer states the hidden problem. A separate Opus call decides, without being told which
  side wrote the answer.

A third prompt asks the model to name the company behind each brief, to catch cases it might remember.

## Results
| Set | | Right | Caught | Cost | Time per case |
|---|---|---|---|---|---|
| Clear | 2.0.0 default (one Advisor) | 6 of 6 | - | $2.18 | 67 s |
| Clear | 1.4.0 Standard (four agents) | 6 of 6 | - | $5.69 | 148 s |
| Clear | Single prompt | 6 of 6 | - | $0.44 | 14 s |
| Hard | 2.0.0 default (one Advisor) | 6 of 6 | 6 of 6 | $2.17 | 70 s |
| Hard | 1.4.0 Standard (four agents) | 6 of 6 | 6 of 6 | $6.43 | 173 s |
| Hard | Single prompt | 6 of 6 | 6 of 6 | $0.47 | 16 s |

The single-prompt rows are from the 2.0.0 run; the 1.4.0 runs gave the same scores. 1.4.0 Standard ran the Believer and Skeptic on
Sonnet and the Investor and Judge on Opus. 2.0.0 `--deep` runs all four on Opus and has been checked on one case only (right, $1.10,
138 s). The model recognised none of the cases. Full tables: [results/](results/).

**What it shows:** given a complete written brief, all three reach the right verdict and catch hidden problems. There is no evidence
that four agents decide better than one, or that the plugin decides better than a plain prompt. That is why one pass is the default.

**What it can't show:** everything scored full marks, so a small difference would be invisible, and each case ran once per version.
The Advisor was written after the cases, by the same author, so its score isn't fully independent. The benchmark doesn't test web
research, source checking, messy real briefs, or how useful the reasoning and test plan are.

## Earlier result, not a fair test
The first set used five disguised famous companies. The single prompt scored 5 of 5. The council scored 3, and was cautious on 2.
The model named every company with 97 to 99% confidence, so either side may have remembered the outcome. Those cases were
replaced; they are in the git history at commit `ec42388`, and the result is still in `results/` (the 1404 files).
