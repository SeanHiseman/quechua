# When a khipu group leaves out or moves a colour, does the amount follow the colour?

Exploratory research note · 2 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](test.py) · [Output](test.txt)

**Partly, and the evidence is fragile.** On cords that are off their usual place, amounts go with the usual amounts of
their **colour** and, about as strongly, with those of their **place**. The fixed test for colour passes. The support comes
from groups that leave out or add a colour; where two colours simply swap places, the amounts mostly stay with the place.
Nobody has reviewed this, and it deciphers nothing.

## The question

Many khipus repeat a colour sequence from group to group. While the order is fixed, colour and place are the same thing.
Mariano Pumajulka, a village keeper, said in 1935 (reported in Hyland 2016) that on his village's khipu the colours were
lineages in a fixed order. If a colour stands for a lasting category, its amounts should move with it when a group departs
from the usual order. We took the usual order (the template) and its usual amounts from the regular groups of each khipu,
and looked at the irregular ones.

## Main result

19 khipus, 11 families (find places), 121 irregular groups, 272 cords, Open Khipu Repository 2.1.0.

The fit is *amount = a x (usual amount of this colour) + b x (usual amount of this place)*, on logarithms, compared within
each group. Pure colour would give a = 1 and b = 0; pure place the reverse.

| | Found | Test |
|---|---:|---|
| a, colour | **0.56** | p = 0.001 with families as units |
| b, place | 0.47 | p = 0.047 |
| a when the irregular pattern is put on a regular group instead (fake irregularity) | 0.03 | p = 0.0002 that chance reaches 0.56 |

The rules call this "colour" (both tests pass and a > b). **a and b are close: this is not "colour rather than place".**
Power before the run was 96% even for a colour effect at half strength, with under 2% wrong "colour" verdicts
([power.txt](power.txt)).

## Where it comes from, and what weakens it

| Check | a colour | b place | p for colour |
|---|---:|---:|---:|
| Only colours left out or added (15 khipus) | 0.89 | 0.04 | 0.027 |
| Only colours exchanged (12 khipus) | 0.16 | 0.84 | 0.28 |
| Broken cords used | 0.60 | 0.24 | **0.088** |
| Without any one family | 0.35 to 0.61 | | at most 0.018 |
| Without any one khipu | 0.32 to 0.63 | | **up to 0.115** (without UR195) |
| Without HP017 (27% of the weight) | **0.32** | **0.60** | 0.003; place is now larger |
| First place left out (possible header) | 0.57 | 0.79 | 0.031 |
| Subtotals left out / copied groups once | 0.57 / 0.63 | 0.46 / 0.41 | 0.001 / 0.003 |
| No zero amounts | 0.69 | 0.42 | 0.012 |
| Two regular groups enough (33 khipus) | 0.53 | 0.48 | 0.008 |

- **Exchanges.** This is the cleanest case, since nothing is missing and "place" has one meaning. Colour is not shown
  there. An earlier study (below) found the same.
- **Left out or added: what it can mean.** When a group skips a colour, the later cords move up one place, so "the
  amount follows its colour" and "the amount keeps its slot, and one slot was skipped" say the same thing; colour is then
  the visible label of the slot. Only exchanged colours separate colour from slot, and there the estimate favours place
  (0.84 against 0.16, though neither is clearly shown). Added after the run ([after.py](after.py),
  [after.txt](after.txt)): counting places from the last cord, or stretching the template over the group, leaves colour at
  0.87 to 0.89 (p 0.035 to 0.066).
- **Few khipus carry it.** Removing one khipu can lift p above 0.05 or put place ahead of colour. The weight is uneven:
  HP017 and UR195 (both strong colour khipus in the earlier study) and HP003 hold about half.
- Only 4 khipus use plain colour codes throughout; nothing can be said about them alone.
- Who knotted the khipus is unknown, and "family" is only a coarse find place.

## Can it be taken further? Not with the data we have

Counts made after the run, by one program not included here; no amounts or short-group widths were read.

- **A fresh sample: none.** In our copy of the Khipu Field Guide (730 workbooks), no khipu outside Open Khipu Repository
  2.1.0 has both a template and an irregular group. The 33 khipus with only two regular groups needed are not fresh: their
  result is in the table above.
- **Did makers leave a gap where a colour is missing?** If so, colour was not needed to tell which cord was missing; if
  not, it was the only visible sign. Neither database records where each cord sits inside a group, only where groups lie.
  Group widths exist for 26 usable groups (8 khipus, 6 find places; 14 groups on one khipu), mostly rounded to 0.5 cm,
  about two cord spacings. In a simulation a test would find gaps, if all were left, 75% of the time, but would show
  their absence only 33% of the time. It was not run.

## What it means

If it holds, colour marks a category that stays with its amounts from group to group **within a khipu**, which fits the
keeper's account. It does not say which category, and gives no colour a meaning. As it stands it is a lead with one
passed test, not an established rule.

## Earlier work

[*What the khipus add up to*](https://github.com/dariodemh/quipus) (v2.1.2, `analisis/ds/n_color_posicion`) asked which of
colour and place carries value, and concluded that colour is mainly layout. It compared groups of equal size, and its test
of exchanged colours found no reliable support for colour. It did not use groups that leave a colour out or add one. The
new part here is those groups. We know of no other test of them; our search was short.

## Files and checks

- [common.py](common.py), [power.py](power.py), [test.py](test.py): program. [check.py](check.py) (numpy, pandas): second
  program, written from the text of the rules by the same author. With amounts shuffled ([fake.txt](fake.txt),
  [fake_check.txt](fake_check.txt)) and on the real run ([check.txt](check.txt)) they agree on every count, slope and
  family p; the placebo differs only by its own random draws.
- Checksums before the real run: [FROZEN.sha256](FROZEN.sha256). **One change after it:** `test.py` stopped at side check 8
  on a division by zero, so `slopes` in `common.py` got two lines returning zero when the two columns coincide. The main
  result, printed before the stop, did not change. `check.py` never stopped.
- The amounts of irregular groups were not read before the rules. Column amounts of regular groups were.

Run from the repository root with `data/khipu.db` in place (see [data](../../data/README.md)):

```sh
cd studies/colour-or-place
python power.py
python test.py
python check.py
python after.py
```
