# Do neighbouring groups avoid sharing a colour?

Exploratory research note · 29 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](neighbours.py) · [Results per khipu](khipus.csv) · [UR231 check](ur231.py)

**Not as a general rule.** On the six Santa khipus only 1 of 127 neighbouring groups shares a colour ([study](../santa-names/README.md)). Other khipus do not follow this. The reverse idea, that khipus which break the rule are better places to look for words, also fails on the richest example.

## The test

| Method | Khipus | Matching neighbours | Expected by chance | Khipus at or below half of expected | Fixed reading |
|---|---:|---:|---:|---:|---|
| Groups separated by a real gap | 10 | 62 | 43 | 1 | No rule |
| Bands of constant width, ignoring recorded groups | 8 | 22 | 37 | 4 | Local habit |

A general rule needed at most half the expected matches overall, and at least two thirds of khipus at or below half of their own figure.

Two khipus avoid matches at p < 0.01, both by the width method: KH0162 (UR1146, 0 of 11) and KH0263 (UR028, 0 of 12). KH0263 simply alternates two colours. Two khipus repeat colours more than chance at p < 0.01: KH0517 (UR278) and KH0436 (UR198). With 18 tests, none of these is strong alone.

Changing the minimum gap after the fact moves the gap total from above chance (62 against 43 at 1 cm) to below it (89 against 112 at 0.5 cm, 16 khipus). At most two khipus reach half of expected at any setting tried, so the reading does not change.

## UR231: colour without numbers

UR231 (KH0468, Ica/Pisco) has 28 colours among the 76 groups tested and more matches than expected. **50 of its 80 groups have a colour and no recorded knots**, on side cords either. That could look like writing in colour alone.

It is better explained as a form with empty lines. The cataloguer's note already says the groups come in sets of 14. Two checks support that:

| Feature | Best repeat distance | Agreement at that distance | Best agreement after shuffling | p |
|---|---:|---:|---:|---:|
| Colour | 14 groups | 24% | 12% | 0.0005 |
| Knotted or knotless | 14 groups | 85% | 65% | 0.0005 |

Lined up on one recurring numbered group, there are six sections. Three slots have numbers in all six sections. Five slots are knotless in all six. A knotless group therefore looks like a standing category with nothing entered. Exact colour is less stable than position, though shades often stay close.

This does not say what any category is. It does show a fixed list of things, in a fixed order, kept even when there was nothing to count. A [comparison with Spanish recitations](../ur231-recitations/README.md) did not identify it.

## Limits

- Few khipus qualify: 18 of more than 600. Most have too few single-colour groups or no measured gaps.
- A cataloguer may have split groups where the colour changed. Requiring a real gap, or ignoring recorded groups, reduces this problem but does not remove it.
- The UR231 checks were chosen after seeing the main result. The section alignment was made by eye from one recurring group, and the first two sections are shorter than 14. Two joined fragments make up this khipu.
- "Knotless" means no knot is recorded. 150 of its 864 pendants are broken.

## Reproduce

From the repository root, with `data/khipu.db` in place:

```sh
python studies/colour-neighbours/neighbours.py
python studies/colour-neighbours/ur231.py
```
