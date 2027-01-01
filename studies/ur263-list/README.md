# UR263 goes through one list again and again

Exploratory research note · 31 December 2026 · Claude Code · [Rules](RULES.md) · [Test](passes.py) · [Reproduce](#reproduce)

**With fragment 1 read from its last cord to its first, UR263 (KH0499, Incahuasi) shows the same list of entries at least twice, probably three times.** In an entry of three cords, the first two numbers stay the same from one pass to the next. The third changes. Every completed pass closes with the same formula: 1, 9 and an amount on a green cord.

The question was whether the three fragments join. **That cannot be told from the numbers.** UR262, found wrapped together with UR263, is not a missing piece.

## Two passes side by side

Both are on fragment 1. `~` is broken with some knots left, `?` has nothing left.

| Entry | Earlier pass (clusters 34 to 19) | Later pass (18 to 4) | First two |
|---:|---|---|---|
| 1 | 2 | 2 ? ? | same |
| 2 | 5 1 13 | 1~ | differ |
| 3 | 1 1 0 ? | 0 | differ |
| 4 | 1~ 6 **5** | 1 6~ **5** | same |
| 5 | 0 2 **5~** ? | 0 2~ **5** | same |
| 6 | ? 3 **12** | ? 3 **2** | same |
| 7 | 0 2 **0** ? | ? 2~ **1** 8 | same |
| 8 | 1 5 **4** ? | 1 5 **4** | same |
| 9 | 1 ? **3** | 1~ 4 **2** | same |
| 10 | 0 1~ **2~** ? | 0 1 **1** | same |
| 11 | 0 0 **8** | 0 0 **10** | same |
| 12 | 0 2 **2** ? | 0 1 **1** | differ |
| close | 1~ 9 **4** | 1~ 9 **12** | same |

"Same" means that no surviving number disagrees. Each pass has two more clusters before entry 1, too broken to compare, and cluster 28 has no partner. Entries 2 and 3 are single cords in the later pass, so the match there is weak.

**A cautious reading: the first two cords say which entry it is, and the third gives its amount.** They could also be two quantities that did not change between passes. Nothing here says what the entries were.

## How sure

| Test | Result | Status |
|---|---|---|
| All five 9s on the khipu hang directly before the five green cords | 1 in 720 million by chance; the cord before is a 1 in all four cases where it survives | Seen first, but far beyond luck |
| Two passes on fragment 1, cord by cord | p = 0.010 | Seen first, then scored under fixed rules |
| Same, cluster by cluster: first two cords | p = 0.0002 | Added afterwards |
| Same: third and fourth cords | p = 1.0 | Added afterwards |
| Last section of fragment 3 against fragment 1 | p = 0.007 | Seen first, then scored under fixed rules |
| First section of fragment 3 | p = 0.10 | Blind: cannot tell, badly broken |
| Fragment 2, either direction | p = 0.38 and 0.77 | Blind: cannot tell |
| The list on 489 other khipus | Best 100, against 103 with a shuffled list | Not found |

p is the share of shuffled lists that match as well. The clusters were kept whole and only their order was mixed. The two controls, sections matched back to front, find nothing (p = 0.82 and 0.92).

The repeat across fragments matters most. Fragment 3 is a separate piece, tied the other way, and it carries the list in the same order once fragment 1 is reversed. **That also confirms the reversal.** The green cords do so again: they open the sections of fragment 1 as catalogued and close those of fragment 3.

The four widest gaps between clusters all follow a green cord. The fifth green cord is the last cord of the khipu.

## The joins

- **UR262 is a khipu of its own.** It has a finished start, a knotted end and a brown main cord. UR263's main cord is white with dark brown.
- **Fragment 3 comes last.** It has the knotted end.
- **Fragment 1 is broken inside the list at both ends.** Read in the new direction, it starts near the end of a pass (11 ?, then 0 2 1, then 1 9 5) and stops two or three entries into another.
- The cords 11 and `?` at that start may be what is left of entry 11, which reads 0 0 8 and 0 0 10 elsewhere. The piece before it would then end in 0, 0. Neither end of fragment 2 shows that.
- Fragment 2 has no 9 and no green cord, so it holds no end of a pass. Its place stays open.

## Limits

- 121 of the 236 main cords are broken or frayed. Many numbers are only what survives.
- The repetition was noticed by eye before it was scored. None of the blind tests confirms it.
- Small numbers dominate: 0, 1 and 2 match easily. The rarer matches (6, 5, 3, 9) carry the result.
- Five amounts on green cords (5~, 4, 12, 14, 5) are too few to tell whether they are totals.

## Best next step

Search every khipu for lists that repeat *within* it, with the first cords of each entry fixed and the last one varying. The rules can be fixed in advance from UR263, so this would be a blind test of whether first cords name the entry.

*Done: [no other khipu shows this habit](../repeated-lists/README.md).*

On the object, a photograph of the three fragments could settle their order and show the green cords.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ur263-list/passes.py layout test ends corpus after
```

It takes one to three minutes, most of it `corpus`; the other stages take about half a minute together. `FROZEN.sha256` was saved before scoring. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out. The cord order comes from `khipu.db`, because the master table has it wrong ([details](../turned-pieces/README.md)).

Sources: [turned-pieces](../turned-pieces/README.md); catalogue notes in `khipu.db`, which suggested reversing fragment 1. [inkawasi-twelve](../inkawasi-twelve/README.md) found another list, of twelve amounts, shared by two other Incahuasi khipus.
