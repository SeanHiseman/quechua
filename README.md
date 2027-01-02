# Khipu research notes

Exploratory studies of khipus, the Andean cord records. Each folder holds one note (`README.md`), the script that checks it and any figures.

Start with [the four-cord colour pattern](studies/ica-colour-pattern/README.md). These are research notes: they do not supply a translation.

## Studies

### Ica region

- [A four-cord colour pattern in three Ica-region khipus](studies/ica-colour-pattern/README.md)
- [Where a khipu branches, and what its colours can tell us](studies/ica-markers/README.md)

### Santa Valley

- [Reading a Santa Valley account across 100](studies/santa-decimal-places/README.md)
- [What can the Santa accounts be counting?](studies/santa-cohorts/README.md)
- [Can cord colours distinguish two balances?](studies/santa-balances/README.md)
- [A loose cord on UR092 and the Santa total of 359](studies/santa-register/README.md)

### Paracas

- [How a colour cue and two balances point to 120 on UR118](studies/paracas-fields/README.md)

### Leymebamba

- [Reading the same twenty entries in two orders](studies/leymebamba-rows/README.md)
- [Two accounts of 225 and a change in the order of four rows](studies/leymebamba-cycles/README.md)
- [Eight matching breakdowns on a Leymebamba khipu](studies/ur005-to-ur007/README.md)

### Nazca and Arica

- [Seventy paired entries and a dark side cord at Atarco](studies/atarco-paired-entries/README.md)
- [Two possible hundreds on the Nazca khipu UR113](studies/nazca-ur113/README.md)
- [How much is one group of knots worth?](studies/arica-ur058b/README.md)

### Pachacamac and Huacho

- [A recurring middle row and a possible lost 2 in the Berlin accounts](studies/berlin-three-rows/README.md)
- [Reading the three rows of UR232 from their cords and totals](studies/berlin-row-readings/README.md)
- [A possible reading of 445 on AS175](studies/berlin-side-cords/README.md)

### Inkawasi and Chucuito

- [Two possible adjustment entries at Inkawasi](studies/inkawasi-adjustments/README.md)
- [Do some figure-eight knots count as halves? Reconstructing an Inkawasi account of 1,505](studies/inkawasi-halves/README.md)
- [Twelve entries shared across two Inkawasi khipus?](studies/inkawasi-twelve/README.md)
- [A possible 220 on UR271 and two rows of eleven](studies/inkawasi-ur271/README.md)
- [A possible misplaced group of 507 animals in a Chucuito khipu recitation](studies/chucuito-herd-account/README.md)

There is also an [archive search prompt](studies/chucuito-herd-account/archive-search.md) for a documentary counterpart to Santa Valley UR089.

### Across regions

- [Do khipus from different places fill in one form of nine places?](studies/nine-place-form/README.md) (same layout, different content)
- [What goes with an amount when it is knotted again?](studies/travels-with-amount/README.md) (nothing established)
- [Do khipus with repeating colour sequences hold larger amounts?](studies/seriated-amounts/README.md) (re-check of a published result: it stands, at a smaller size)
- [When a group leaves out or moves a colour, does the amount follow the colour?](studies/colour-or-place/README.md) (partly; fragile)

## Running the scripts

Python 3.11 or later, standard library only. Put the inputs in [`data/`](data/README.md), then run a script from the repository root:

```sh
python studies/ica-colour-pattern/ica.py
```
