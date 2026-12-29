# Benchmark

Runs the council and a single plain Opus prompt on the same briefs, with web access off, and compares the verdicts.

```
python3 benchmark/run.py --level standard
```

Needs the `claude` command, signed in. A full Standard run reported a cost of about $6.
Use `--cases 1,4` to run a few cases, `--level` to change the council level and `--jobs` to change how many run at once.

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

## Results (1.4.0, Standard)
| Set | | Right | Caught | Cost | Time per case |
|---|---|---|---|---|---|
| Clear | Council | 6 of 6 | - | $5.69 | 148 s |
| Clear | Single prompt | 6 of 6 | - | $0.43 | 12 s |
| Hard | Council | 6 of 6 | 6 of 6 | $6.43 | 173 s |
| Hard | Single prompt | 6 of 6 | 6 of 6 | $0.49 | 16 s |

The model recognised none of the cases. Full tables: [results/](results/). The single prompt had a 400-word limit in the clear
run and none in the hard run.

**What it shows:** given a complete written brief, the council reaches the right verdict, isn't overcautious and catches hidden
problems. So does one Opus prompt, at about a thirteenth of the cost. There is no evidence that the council gives better verdicts.

**What it can't show:** both sides scored full marks, so a small difference would be invisible, and each case ran once. It doesn't
test web research, source checking, messy real briefs, or how useful the reasoning and test plan are.

## Earlier result, not a fair test
The first set used five disguised famous companies. The single prompt scored 5 of 5. The council scored 3, and was cautious on 2.
The model named every company with 97 to 99% confidence, so either side may have remembered the outcome. Those cases were
replaced; they are in the git history at commit `14ea449`, and the result is still in `results/` (the 1404 files).
