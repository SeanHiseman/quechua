"""Reconstruct the 133 Santa groups and check the two passes on UR092."""
import csv
import sqlite3
from collections import Counter, defaultdict
from itertools import permutations
from pathlib import Path

data = Path(__file__).resolve().parents[2] / "data"


def groups():
    cords = defaultdict(list)
    with (data / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if "UR087" <= r["kfg_id"] <= "UR092" and r["tipo"] == "p" and r["nivel"] == "0":
                cords[r["kfg_id"]].append(r)
    result = {}
    for k, rows in sorted(cords.items()):
        sizes = Counter(r["grupo"] for r in rows)
        # Omit isolated markers. Medrano and Urton, note 9, start the ten
        # like-coloured cords of UR090 at p57 and count only the first six.
        keep = [r for r in rows if sizes[r["grupo"]] > 1 and not
                (k == "UR090" and r["cuerda"] in {"p31", "p38", "p63", "p64", "p65", "p66"})]
        keep.sort(key=lambda r: int(r["cuerda"][1:]))
        assert len(keep) % 6 == 0
        result[k] = [keep[j:j+6] for j in range(0, len(keep), 6)]
    assert list(map(len, result.values())) == [48, 9, 34, 17, 15, 10]
    return result


def totals(rows):
    db = sqlite3.connect((data / "khipu.db").as_uri() + "?mode=ro", uri=True)
    okr = {(k, f"p{n}"): v for k, n, v in db.execute("""
        SELECT investigator_num, cord_ordinal, coalesce(sum(knot_value_type), 0)
        FROM cord JOIN khipu_main USING(khipu_id) LEFT JOIN knot USING(cord_id)
        WHERE investigator_num BETWEEN 'UR087' AND 'UR092' AND cord_level=1
        GROUP BY cord_id""")}
    master = recorded = 0
    missing = {}
    for k, block in rows.items():
        a = sum(int(r[0]["valor"]) for r in block)
        b = sum(okr[k, r[0]["cuerda"]] for r in block)
        print(k, "first cord sums, master and OKR", a, b)
        for row in block:
            p = row[0]["cuerda"]
            if int(row[0]["valor"]) != okr[k, p]:
                print("Disagreement", k, p, row[0]["nudos"], okr[k, p])
        master += a
        recorded += b
        tests = []
        for left, middle, right in zip(block, block[1:], block[2:]):
            target = okr[k, left[0]["cuerda"]]
            if target and target == okr[k, right[0]["cuerda"]] and any(
                    okr[k, r["cuerda"]] for r in middle[1:]):
                p = middle[0]["cuerda"]
                if okr[k, p]:
                    tests.append(target == okr[k, p])
                elif middle[0]["terminacion"] == "B":
                    missing[k, p] = target
                if target != okr[k, p]:
                    print("Flanking prediction", p, target, "recorded", okr[k, p])
        print("Positive centres matching both neighbours", sum(tests), "/", len(tests))
    assert (master, recorded) == (369, 360)
    loose = rows["UR092"][1]
    revised = recorded - okr["UR092", loose[0]["cuerda"]] + okr["UR092", loose[1]["cuerda"]]
    assert missing == {("UR089", "p171"): 4, ("UR090", "p45"): 5}
    print("After moving p7 behind p8", revised, "with estimates", revised + sum(missing.values()))


def outgoing(r):
    return r[1]+r[2], r[3]+r[4], r[5]


def incoming(r):
    return r[1], r[3], r[4]


def compare(rows, fixed, label):
    early, late = rows[:5], rows[5:]

    def possibilities(r, read):
        return {read(r[:fixed]+p) for p in permutations(r[fixed:])}

    a = [possibilities(r, outgoing) for r in early]
    b = [possibilities(r, incoming) for r in late]
    links = [[x & y for y in b] for x in a]
    scores = Counter(sum(bool(links[i][j]) for i, j in enumerate(order))
                     for order in permutations(range(5)))
    print(label, "same colour", sum(bool(links[i][i]) for i in range(5)), "all pairings", scores)
    if label == "First held aside":
        print("Possible partners", [[j+1 for j, v in enumerate(row) if v] for row in links])
        print("Same-colour triples", [{tuple(sorted(t)) for t in links[i][i]} for i in range(5)])
        reverse = sum(bool(possibilities(x, outgoing) & possibilities(y, incoming))
                      for x in late for y in early)
        print("Reverse links out of 25", reverse)
        assert scores[5] == 2 and reverse == 0


def ur092(block):
    rows = [tuple(int(r["valor"]) for r in row) for row in block]
    assert all(a[0]["color"] == b[0]["color"] for a, b in zip(block, block[5:]))
    print("Exact catalogue pairs", [i+1 for i in range(5) if outgoing(rows[i]) == incoming(rows[i+5])])
    loose, rest = rows[1][0], rows[1][1:]
    for j in range(6):
        candidate = rest[:j] + (loose,) + rest[j:]
        print("p7 in slot", j+1, candidate, outgoing(candidate), incoming(rows[6]))
    compare(rows, 1, "Catalogue first cord")
    rows[1] = rest[:4] + (loose,) + rest[4:]
    compare(rows, 1, "First held aside")
    compare(rows, 2, "First and second fixed")
    compare([(r[1], r[0], *r[2:]) for r in rows], 1, "Second held aside")
    compare(rows, 0, "Any position held aside")
    # One possible role assignment, preserving all amounts and colour boundaries.
    for i, order in [(2, (0,1,5,2,3,4)), (4, (0,1,3,2,4,5)), (9, (0,1,3,2,5,4))]:
        rows[i] = tuple(rows[i][j] for j in order)
    assert all(outgoing(a) == incoming(b) for a, b in zip(rows, rows[5:]))
    print("Example reading", rows)


if __name__ == "__main__":
    santa = groups()
    totals(santa)
    ur092(santa["UR092"])
