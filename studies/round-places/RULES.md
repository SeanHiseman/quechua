# Rules: do some places hold round numbers and others exact ones?

Written 31 December 2026 by Claude Code, before the test was run. The question comes from [MM001](../mm001-form/README.md), where green and yellow-brown cords hold full tens and first cords hold exact numbers. MM001 is left out.

## What counts

- Only main cords with an intact end (`K`). A break takes away the units, so broken cords look rounder (report 11 of *What the khipus add up to*: 58% against 29%).
- Only numbers of 10 or more. A number counts once per place, so a place that repeats one amount is not taken for a place of round numbers.
- Numbers are compared only with others of similar size: 10–19, 20–49, 50–99, 100–199, 200–499, 500–999, 1000 and up.
- One khipu per family of copies and pieces: the one with most numbers. A khipu needs five full tens and five exact numbers that can be compared.

## Three tests

| Test | A place is | Compared within |
|---|---|---|
| form | the position in a group, where four or more groups share size and at least 70% of a pattern of two or more colours | groups of that size |
| position | the position in a group, where four or more groups share size; colours ignored | groups of that size |
| colour | a colour, on any khipu | the same group of cords |

The score is how unevenly full tens are spread over the places. Luck: "full ten" and "exact" are exchanged between numbers of similar size on the same khipu (4,000 times). All khipus are added up, each on its own scale.

- **Pass:** p for all khipus together below 0.05 after Holm correction for the three tests.
- **Single khipus:** Benjamini-Hochberg at 5% within each test.
- **First cord:** on MM001 the first cord is exact. If that is general, first cords have fewer full tens (one-sided p < 0.05, in "form" and "position"). The last cord is shown for comparison only.

## Power, measured before the test

Planted: a third of the places with 85% full tens, the rest with 30%.

| Khipus | form (11) | position (34) | colour (35) |
|---|---:|---:|---:|
| 10% have it | 7 of 60 | 22 of 60 | 18 of 60 |
| 25% | 34 of 60 | 55 of 60 | 34 of 60 |
| 50% | 57 of 60 | 60 of 60 | 60 of 60 |

A single khipu that has it is caught 55–60% of the time (colour 31–33%). If a test fails, the answer is "not common", not "never".

## Already seen

- Numbers of many khipus in earlier studies here, including UR263, UR277, UR1176, UR1057, UR1166, UR190 and the Santa and Paracas accounts. I did not look at how their full tens fall by place.
- Report 11 found that whole khipus differ in how round they are. This test takes that out, since it compares only within a khipu.
- `outline` showed how many numbers and full tens there are, not where.
