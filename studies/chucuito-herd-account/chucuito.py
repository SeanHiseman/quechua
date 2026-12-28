"""Test a proposed reassignment and predict labels in the Chucuito recitation."""
import csv
import html
import re
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

here = Path(__file__).resolve().parent
inputs = here.parents[1] / "data"
page, master = inputs / "m_13.html", inputs / "maestro_cuerdas.csv"
data = here.parents[2] / "datasets"
if not page.exists():
    page = data / "textos-andinos-recitations/pages/m_13.html"
if not master.exists():
    master = next((data / "what-the-khipus-add-up-to-689").rglob(master.name))

table = page.read_text(encoding="utf-8").split("Spanish Sentences</span>")[1].split("</table>")[0]
text = {int(i): html.unescape(re.sub("<.*?>", "", s)).strip()
        for i, s in re.findall(r"<small>(\d+)&nbsp;.*?</td><td[^>]*>(.*?)</td>", table)}
assert list(text) == list(range(1, 246))

# Each row lists the Spanish opening sentence for the four named classes.
# Columns are carneros grandes, ovejas grandes, carneros pacos, ovejas pacos.
towns = {"Chucuito": (1, 9, 20, 46), "Acora": (27, 34, 54, 62),
         "Ylave": (71, 80, 125, 134), "Yuli": (142, 150, 159, 168),
         "Pomata": (176, 185, 89, 98), "Yunguyo": (107, 115, 192, 201),
         "Cepita": (210, 219, 228, 237)}
starts = [i for i, t in text.items() if "majestad" in t]
assert starts == sorted(i for ids in towns.values() for i in ids)
raw = {}
for n, stop in zip(starts, starts[1:] + [246]):
    raw[n] = [(i, int(v)) for i in range(n, stop)
              for v in re.findall(r"\d+", text[i].replace("veintisiete", "27"))]


def residual(block):
    return sum(v for _, v in block[:2]) - sum(v for _, v in block[2:])


def label(i, amount):
    # Sentence 52 has two clauses, one per quantity.
    if i == 52:
        return "V" if amount == 599 else "D"
    s = text[i].lower()
    for pattern, code in [(r"muri|muert", "M"), ("cuzco", "C"), ("robar|ranchea", "R"),
                          ("villan", "P"), ("caruaj", "A"), ("desaguadero", "D"), ("enteno", "V")]:
        if re.search(pattern, s):
            return code
    raise ValueError(i)


def events(block):
    return "".join(label(*x) for x in block[2:])


def summary(blocks):
    errors = {n: residual(v) for n, v in blocks.items() if residual(v)}
    print("Nonzero residuals", errors, "absolute sum", sum(map(abs, errors.values())))
    print("Fits C M [P] [A] [R] [V] D",
          [n for n, v in blocks.items() if re.fullmatch("CMP?A?R?V?D", events(v))])


for src, v in raw.items():
    for dst, w in raw.items():
        if residual(v) < 0 and residual(w) == -residual(v):
            for size in range(1, len(v)-1):
                for subset in combinations(v[2:], size):
                    if sum(t for i, t in subset) == residual(w):
                        print("Move", src, "to", dst, subset,
                              events(w + list(subset)), events([x for x in v if x not in subset]))

proposal = {n: v.copy() for n, v in raw.items()}
proposal[20].extend(proposal[34][-3:])
del proposal[34][-3:]
summary(raw)
summary(proposal)
deaths = {n: sum(v for i, v in b[2:] if label(i, v) == "M") for n, b in raw.items()}
rates = {n: deaths[n]/sum(v for _, v in b[:2]) for n, b in raw.items()}
print("Deaths and all deductions", sum(deaths.values()), sum(v for b in raw.values() for _, v in b[2:]))
for group in (0, 2):
    pairs = [ids[group:group+2] for ids in towns.values()]
    for selected in [pairs, [(x, y) for x, y in pairs if residual(raw[x]) == residual(raw[y]) == 0]]:
        print("Larger death share in carneros", group, sum(rates[x] > rates[y] for x, y in selected),
              "of", len(selected))
for n in starts:
    print(n, events(raw[n]), events(proposal[n]))
for town, ids in towns.items():
    openings = [raw[n][0][1] for n in ids]
    print(town, "opening order", openings, "increasing", openings == sorted(set(openings)))


def shares(block):
    gross = sum(v for _, v in block[:2])
    return [v/gross for _, v in block]


def predict(blocks, by_size=False):
    # Exclude all four accounts of the test town. Ties use earliest source order.
    sequences = {n: (sorted(v[2:], key=lambda x: -x[1]) if by_size else v[2:])
                 for n, v in blocks.items()}
    scores = Counter()
    for town, held in towns.items():
        train = [n for n in starts if n not in held]
        guess = [Counter(label(*sequences[n][j]) for n in train).most_common(1)[0][0]
                 for j in (0, 1, -1)]
        print(town, "prediction", "".join(guess))
        for n in held:
            seq = sequences[n]
            hits = [label(*seq[j]) == g for j, g in zip((0, 1, -1), guess)]
            scores.update(j for j, hit in enumerate(hits) if hit)
            scores["triple"] += all(hits)
            if by_size:
                continue
            # Copy the event list from the closest same-length account in another town.
            eligible = [k for k in train if len(sequences[k]) == len(seq)]
            if not eligible:
                print("No example of this length", n)
                continue
            target = events(blocks[n])
            scores["classified"] += len(target)
            modal = Counter(events(blocks[k]) for k in eligible).most_common(1)[0][0]
            scores["modal whole"] += modal == target
            scores["modal labels"] += sum(x == y for x, y in zip(target, modal))
            for start in (0, 2):  # include both charges, then try just the deductions
                query = shares(blocks[n])[start:]
                nearest = min(eligible, key=lambda k: sum(
                    abs(x-y) for x, y in zip(query, shares(blocks[k])[start:])))
                copied = events(blocks[nearest])
                scores["whole", start] += target == copied
                scores["labels", start] += sum(x == y for x, y in zip(target, copied))
                if start == 0:
                    print(town, n, "from", nearest, copied, "actual", target)
    print("Size" if by_size else "Order", scores)


predict(raw)
predict(raw, by_size=True)
predict(proposal)

# Literal consecutive pendant values in catalogue order, without crossing gaps.
pendants = defaultdict(dict)
with master.open(encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["tipo"] == "p" and r["nivel"] == "0" and re.fullmatch(r"p\d+", r["cuerda"]):
            cords = pendants[r["kh_id"]]
            n = int(r["cuerda"][1:])
            cords[n] = None if n in cords else int(float(r["valor"] or 0))
print("Objects and unambiguous positions", len(pendants),
      sum(v is not None for cords in pendants.values() for v in cords.values()))
for width in (3, 4):
    windows = {tuple(v for _, v in b[i:i+width]) for blocks in (raw, proposal)
               for b in blocks.values() for i in range(len(b)-width+1)}
    for k, cords in pendants.items():
        for i in cords:
            values = tuple(cords.get(j) for j in range(i, i+width))
            if values in windows:
                print("Match", k, i, values)
