# Do other khipus repeat a list, with the first cords fixed?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](lists.py) · [Reproduce](#reproduce)

**No.** On UR263 the first two cords of each entry stay the same from pass to pass, and the last one varies ([ur263-list](../ur263-list/README.md)). I looked for the same habit on 130 other khipus, with the rules set in advance. It does not appear. For now, "the first cords name the entry" is a reading of UR263 alone and not a rule for khipus.

| Question | Result | Luck alone |
|---|---:|---:|
| Khipus where only the **front half** of the groups returns in order | 1 | about 6 |
| Khipus where only the **back half** returns | 7 | about 6 |
| Khipus where whole groups return in order (p < 0.05) | 4 | about 6 |
| The same, once alternating layouts are allowed for | 0 of 55 | 2.8 |

The rules asked for clearly more fronts than backs (one-sided p < 0.05). The result was p = 0.996.

## Two khipus that passed for another reason

UR1057 and UR1176 passed the first question after correction. They do not repeat a list. **Two kinds of group take turns on them**, and my shuffled comparison mixed the two kinds. Marcia and Robert Ascher's notes already describe both patterns:

- **UR1176:** eight white cords, mostly blank, then nine reddish and dark brown cords, 12 times over.
- **UR1057:** 24 sections, each with a longer and a shorter part.

When groups change places only with groups of the same size and main colour, neither passes (p = 0.12 and 0.08), and no other khipu does. I added this check after seeing the result.

## How far the "no" reaches

- **The test can see such lists.** When I planted one on 126 real khipus, keeping only the front half of each group, it was found on 123 (p < 0.05). Real lists with breaks and gaps are harder.
- **UR263 is itself a weak case here.** Taken as a whole khipu it gives p = 0.036 for the front, 0.45 for the back and 0.16 for whole groups. A list as damaged as this one could be missed elsewhere.
- Only khipus with ten or more groups of three or more main cords were tested. Lists carried by single cords, side cords or colours were not.
- A list must return at least four groups later. Shorter cycles were not looked for.
- An earlier study (report 30 of *What the khipus add up to*) searched for repeated stretches cord by cord and also found them at chance level.

## Best next step

**Read MM001.** While checking the layouts I saw a set of four cords that keeps coming back there: **20, 10, 10, 10**, starting with a green cord (PG) and with white (W) third and yellow-brown (YB) last. Those exact numbers occur 8 times. Five more sets have the same colour order and both middle 10s, with another number first or last (10, 30, 50 or 0).

Between these sets stand larger groups that open with a white cord. In one of them that cord equals the rest: p8 = 180 = 110 + 2 + 40 + 4 + 4 + 20. This is an observation and not a test, and 10 is the commonest number on this khipu after 0. The first job is to count how often such sets and sums arise by luck.

*Done: [MM001 is one form filled in seven times](../mm001-form/README.md). The sets are real; the sum does not hold in rounds 4 to 7.*

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. Before, it was 119 khipus, and 0 of 49 in the last row. The other rows and p-values are the same.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/repeated-lists/lists.py outline train power test after
```

It takes about half a minute and uses six processor cores. `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: [ur263-list](../ur263-list/README.md); Ascher notes in `khipu.db`; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), report 30.
