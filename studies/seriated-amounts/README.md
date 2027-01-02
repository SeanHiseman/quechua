# Do khipus with repeating colour sequences hold larger amounts? A re-check

Exploratory research note · 2 January 2027 · Claude Code

**This re-checks a published result; it is not a new discovery.** Jon Clindaniel (2019, Harvard doctoral thesis,
[chapter 5](https://dash.harvard.edu/handle/1/42029631)) found that "seriated" khipus (repeating colour sequences) hold
larger amounts than "banded" ones (runs of one colour). Under controls fixed beforehand, **the result stands, at a smaller
size**. It does not decipher anything, and nobody has reviewed this note.

**Not blind:** we knew his result, and reproduced it, before writing the [rules](RULES.md).

## Who said what

- **A keeper:** Mariano Pumajulka described, in 1935, a village khipu with a repeating order of colours, one per
  social group (reported in Hyland 2016).
- **An author's inference:** Hyland (2016) proposed that banded khipus record individuals and seriated ones totals over groups.
- **A published test:** Clindaniel (2019) compared the largest amounts in the two kinds.
- **Our data:** what follows. A larger amount fits that proposal; it does not show what any khipu records.

## Reproduction

With the classing code in his appendix, ported to Python 3 and run on the Open Khipu Repository
([output](reproduce.txt)):

| | Banded | Seriated | Log-odds of seriated = | Standard error of slope |
|---|---:|---:|---|---:|
| Thesis | 101 | 168 | -1.209 + 0.786 x log10(largest amount) | 0.164 |
| Here | 103 | 164 | -1.182 + 0.755 x log10(largest amount) | 0.164 |

Two things in the printed code are not in the thesis text, and are needed to get his numbers:

- "Seriated" means that **some pair of neighbouring colours turns up more than four times anywhere** on the khipu. The two
  may be the same colour, and the repeats need not cover any share of it. (158 of our 164 qualify with two different
  colours. A stricter rule of ours, repeats covering half the khipu, found only 58 seriated.)
- The banding function never counts the **last** run of colour. Counting it gives 215 banded khipus, not 103.

## Why length matters

A longer khipu has more chances to meet "more than four", and more cords from which to have a large maximum. Seriated
khipus are longer here (median 69 pendants against 30). So the main measure is the largest of **five non-zero amounts
drawn at random** from each khipu (computed exactly), length is also in the model, and find places are the units.

## Main test

253 khipus (94 banded, 159 seriated) in 81 families (find place, or museum where the place is unknown).

| | Seriated minus banded, in log10 units | 95% interval | p |
|---|---:|---|---:|
| His measure (largest amount), families as units, no length term | +0.52 (about 3.3 times) | 0.32 to 0.73 | < 0.001 |
| **Main test:** largest of five drawn, length in the model | **+0.25 (about 1.8 times)** | 0.06 to 0.43 | 0.008 |

Pass condition: above zero with p < 0.05. **It passes.** In standard deviations the effect is about half of what the
thesis measure suggests (0.31 against 0.64). Power before the run: 99% at the thesis's size, 62% at half of it
([output](power.txt)).

## Side checks

| Check | Difference | p |
|---|---:|---:|
| Median non-zero amount instead | +0.11 | 0.31 |
| Largest of ten drawn | +0.28 | 0.003 |
| Broken cords set to zero | +0.22 | 0.017 |
| His measure with length in the model | +0.34 | < 0.001 |
| Compared within quarters of length (all four positive) | +0.23 | 0.013 |
| Each family weighted equally | +0.30 | 0.030 |
| Within family only (21 families with both kinds) | +0.29 | 0.014 |

- **The typical cord is not shown to be larger** (first row). The difference is in the larger amounts.
- Of the four families with at least three khipus of each kind, three differ in the expected direction (Incahuasi +1.03,
  Ica +0.41, Pachacamac +0.17, Museo Temple Radicati -0.01).

**Fake labels.** We shuffled the order of colours on every khipu, keeping its length and colour mix, and applied the
"more than four" rule again, 200 times.

- The rule picks **more** khipus after shuffling (median 283) than in the real order (243). Passing it is mostly a matter
  of length and colour mix.
- Across all khipus, the slope of the label on the largest amount is 0.37 with shuffled order (95% of shuffles 0.31 to
  0.44) against 0.50 with the real order. Much of that link arises without any real sequence.
- On the five-drawn measure, shuffled labels show no difference (median 0.00, range -0.05 to 0.06) and the real ones do
  (0.11). So something in the real order goes with the amounts.

## Sum links between khipus

If totals are seriated and parts banded, sums should run from banded khipus into seriated ones. In the seven published
links we could class with these rules ([list](links.txt); Puruchuco and Inkawasi only), **none runs from a banded khipu into a seriated
one**. All seven totals are classed seriated; the parts are seriated (four) or both banded and seriated (three). An eighth
link (AS149 to AS143) is not in the database. Two archives are too few to test anything.

## Limits

- Largely the same khipus as the thesis, so this is no independent confirmation. Khipus added to the Khipu Field Guide
  since then were not classed under his rule.
- Find places are coarse, and many khipus have none. Who knotted them is unknown.
- A different rule for "seriated", one that asks for real repetition, might give a different answer. None was tested here.
- One author wrote both programs. The second was written from the text of the rules.

## Files and checks

- [RULES.md](RULES.md), [common.py](common.py), [clindaniel.py](clindaniel.py), [test.py](test.py): rules and program.
- [check.py](check.py): second program. The two agreed on every khipu on shuffled amounts, and on the real run agree on
  all figures except the shuffles of colour order, which use different random numbers ([test.txt](test.txt),
  [check.txt](check.txt)).
- [power.py](power.py), [links.py](links.py). Checksums taken before the real run: [FROZEN.sha256](FROZEN.sha256).
  `links.py` and the reproduction output were written out afterwards.

Run from the repository root with `data/khipu.db` in place (see [data](../../data/README.md)):

```sh
cd studies/seriated-amounts
python test.py
python check.py   # needs numpy and scipy
```
