"""Read the Inkawasi comparisons from OKR. Add --chucuito for the text search."""
import csv
import io
import runpy
import sqlite3
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from itertools import permutations
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
if not db.exists():
    db = next((here.parents[2] / "datasets/open-khipu-repository-2.1.0").rglob(db.name))
con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
rows = con.execute("""
    WITH amounts AS (SELECT cord_id, sum(knot_value_type) v FROM knot GROUP BY cord_id)
    SELECT m.investigator_num, c.cord_id, c.cord_ordinal, c.cord_level, c.pendant_from,
           g.cluster_id, c.cord_classification, coalesce(a.v,0), c.termination
    FROM cord c JOIN khipu_main m USING(khipu_id)
    LEFT JOIN amounts a USING(cord_id)
    LEFT JOIN cord_cluster g ON g.khipu_id=c.khipu_id AND g.cluster_id=c.cluster_id
    ORDER BY c.cord_ordinal,c.cord_id""")
groups = defaultdict(lambda: defaultdict(list))
children = defaultdict(list)
num, val, end, markers = {}, {}, {}, set()
pendants = {}
for k, i, n, level, parent, group, kind, v, term in rows:
    num[i], val[i], end[i] = n, int(v), term
    if level == 1:
        pendants[i] = k
        if group is not None:
            groups[k][group].append(i)
        if kind == "M":
            markers.add(i)
    elif level > 1:
        children[parent].append(i)


def registers(k):
    # Preserve blank groups, dropping only solitary catalogue markers.
    return [row for row in groups[k].values() if len(row) != 1 or row[0] not in markers]


def heads(k):
    return [next((val[i] for i in row if val[i]), 0) for row in registers(k)]


def inkawasi():
    detail = []
    for g, row in enumerate(groups["UR270"].values()):
        if len(row) == 9 and all(children[i] for i in row):
            detail.append((g, sum(val[i] for i in row), sum(val[children[i][0]] for i in row)))
    print("UR270 group, pendants, first subsidiaries", detail)
    a, b = heads("UR274A"), heads("UR274B")
    x, y = heads("UR273A"), heads("UR273B")

    # For each displacement keep the possible (pendant row, subsidiary row) pairs.
    options = defaultdict(set)
    for r, (_, p, _) in enumerate(detail):
        for j, total in enumerate(b):
            if total == p:
                for h, (_, _, s) in enumerate(detail):
                    for i, part in enumerate(a):
                        if abs(part - s) <= 2:
                            options[j-i].add((r, h))

    def scores(order):
        return {d: sum((r, h) in pairs for r, h in enumerate(order))
                for d, pairs in options.items()}

    indices = range(len(detail))
    observed = scores(indices)
    print("Offset scores (unlisted = 0)", sorted(observed.items()))
    best = max(observed.values())
    shift, = [d for d, score in observed.items() if score == best]
    assert (shift, best) == (3, 5)
    matches = [(g, i, s-a[i]) for g, p, s in detail for i, t in enumerate(a)
               if i+shift < len(b) and b[i+shift] == p and abs(s-t) <= 2]
    print("UR270 group, UR274A index, S minus A", matches)
    print("Scores without groups 4 and 5",
          {d: sum(r == h and detail[r][0] not in (4, 5) for r, h in pairs)
           for d, pairs in options.items()})
    print("All permutations, best score", Counter(max(scores(o).values()) for o in permutations(indices)))
    print("Last two fixed", Counter(max(scores(o+(5, 6)).values()) for o in permutations(range(5))))

    print("index, 274A, shifted 274B, total, 273A, 273B, total, difference")
    for i in range(9, 15):
        u, v = a[i]+b[i+shift], x[i]+y[i]
        print(i, a[i], b[i+shift], u, x[i], y[i], v, u-v)

    # Test both sides and either sign, across the corpus, before filtering by colour.
    edges = [(k, num[i], val[i], val[c]) for i, k in pendants.items()
             for c in children[i] if val[i] > 0 and val[c] > 0]
    print("Positive pairs and objects", len(edges), len({e[0] for e in edges}))
    hits = []
    for r, (l, m, s, t) in enumerate(zip(a, b[shift:], x, y)):
        if min(l, m, s, t) <= 0:
            continue
        u, v = l+m, s+t
        found = [(k, n, p, c) for k, n, p, c in edges if p in (u, v) and c == abs(u-v)]
        print("Search", r, u, v, u-v, found)
        hits.extend((r, k, n) for k, n, _, _ in found)
    assert hits == [(11, "UR266", 109), (12, "UR266", 113)]
    for k in ("UR274A", "UR274B", "UR273A", "UR273B"):
        start = 9 + (shift if k == "UR274B" else 0)
        print(k, "first positive pendants (* broken)", [
            next((str(num[i]) + ("*" if end[i] == "B" else "") for i in row if val[i]), "-")
            for row in registers(k)[start:start+6]])

    colors = dict(con.execute("""SELECT cord_id, full_color FROM ascher_cord_color
        WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1"""))
    print("UR266 white pendants with attachments")
    simple = {}
    for row in groups["UR266"].values():
        for i in row:
            if colors.get(i) != "W" or not children[i]:
                continue
            print(num[i], val[i], [(val[c], colors.get(c), end[c], len(children[c])) for c in children[i]])
            if len(children[i]) != 1 or children[children[i][0]]:
                continue
            c = children[i][0]
            simple[num[i]] = val[i], val[c]
            print("Simple", num[i], "minus, plus", val[i]-val[c], val[i]+val[c])
    assert set(simple) == {86, 109, 113}
    for k, start in [("UR274A", 39), ("UR274B", 62)]:
        print(k, "two internal decompositions", [
            [(num[i], val[i], end[i]) for i in row] for row in registers(k)
            if start <= num[row[0]] < start+6])
    for k in ("UR269", "UR275"):
        print(k, "nearby groups", {num[r[0]]: [val[i] for i in r] for r in registers(k)
                                   if num[r[0]] in ((10, 38, 64, 80, 96) if k == "UR269"
                                                   else (66, 82, 85, 88, 91, 94, 97))})

    # Search all uninterrupted two-row starts in both halves, with no fixed offset.
    pair = [simple[n] for n in (109, 113)]
    expected = {("UR274", 0): [(11, 11+shift)], ("UR273", -1): [(11, 11)]}
    for name, left, right in [("UR274", a, b), ("UR273", x, y)]:
        for sign in (0, -1, 1):
            target = tuple(p + sign*s for p, s in pair)
            hits = [(i, j) for i in range(len(left)-1) for j in range(len(right)-1)
                    if (left[i]+right[j], left[i+1]+right[j+1]) == target]
            print(name, target, "starts", hits)
            assert hits == expected.get((name, sign), [])


def family(i):
    yield val[i]
    for j in children[i]:
        yield from family(j)


def chucuito():
    with redirect_stdout(io.StringIO()):
        src = runpy.run_path(str(here.parent / "chucuito-herd-account/chucuito.py"))
    loose = defaultdict(Counter)
    with src["master"].open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            loose[r["kh_id"]][int(float(r["valor"] or 0))] += 1
    rows = [(k, g, [v for i in row for v in family(i)])
            for k, obj in groups.items() for g, row in obj.items()]
    print("Objects, groups, cords", len(groups), len(rows), sum(len(w) for _, _, w in rows))
    for edition in ("raw", "proposal"):
        accounts = {n: [v for _, v in block] for n, block in src[edition].items()}
        hits = [(k,n) for k,c in loose.items() for n,w in accounts.items() if Counter(w) <= c]
        print(edition, "whole objects", len(loose), len(hits), Counter(n for _,n in hits))
        covers, ordered = Counter(), Counter()
        for k, g, seq in rows:
            c = Counter(seq)
            for n, w in accounts.items():
                for name, part in [("charges", w[:2]), ("deductions", w[2:]), ("all", w)]:
                    if part[0] not in c or not Counter(part) <= c:
                        continue
                    covers[name] += 1
                    if name == "all":
                        print("Full inventory", k, g, n)
                    if any(s[t:t+len(part)] == part for s in (seq, seq[::-1]) for t in range(len(seq))):
                        ordered[name] += 1
        print("Inventory and ordered", covers, ordered)
        assert covers == {"charges": 41, "deductions": 15, "all": 1}
        assert ordered == {"charges": 5}


inkawasi()
if "--chucuito" in sys.argv:
    chucuito()
