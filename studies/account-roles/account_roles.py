"""Do side-cord colours mark bookkeeping roles? Run: python studies/account-roles/account_roles.py [gate|search|roles|plant|colour]"""
import csv
import random
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations, groupby, permutations
from math import comb, log2, log10
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER = HERE.parents[1] / "data/maestro_cuerdas.csv"
SEED, SHUFFLES = 2026, 10_000

# Row starts from ../santa-balances/openings.py. UR092 is counted in sixes from p1.
interleaved = [1, 8, 15, 22, 28, 34, 41, 48, 55, 62, 69, 76, 82, 89, 96, 103, 110, 116, 122, 128, 134, 140, 146, 152,
               158, 164, 170, 176, 183, 189, 195, 201, 208, 214, 220, 226, 233, 239, 245, 251, 258, 264, 270, 276,
               283, 289, 295, 301]
SANTA = {
    "UR087": [interleaved],
    "UR088": [list(range(1, 44, 6))],
    "UR089": [list(range(n, n+60, 6)) for n in (1, 74, 141)],
    "UR090": [[1, 7, 13, 19, 25, 32, 39, 45, 51, 61, 67, 73, 79, 85, 91, 97, 103]],
    "UR091": [list(range(1, 50, 6))],
    "UR092": [list(range(1, 60, 6))],
}
PARACAS = ("UR118", "UR119")


def load(colour=False):
    """Main cords and direct side cords. Colours are read only on request."""
    main, sides, group, name = defaultdict(dict), defaultdict(list), defaultdict(dict), {}
    with MASTER.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            k = r["kfg_id"] or r["kh_id"]
            name[k] = r["kh_id"]
            if r["tipo"] != "p":
                continue
            v = int(float(r["valor"])) if r["valor"] and r["nudos"] else None
            if r["nivel"] == "0" and re.fullmatch(r"p\d+", r["cuerda"]):
                p = int(r["cuerda"][1:])
                main[k][p] = v, r["terminacion"] == "B"
                group[k][p] = r["grupo"]
            elif r["nivel"] == "1" and re.fullmatch(r"p\d+", r["padre"]):
                sides[k, int(r["padre"][1:])].append((v, r["terminacion"] == "B", r["color"] if colour else None))
    return main, sides, group, name


def side(k, p):
    return sum(v or 0 for v, *_ in sides[k, p])


def amount(k, p, zero):
    v, broken = main[k][p]
    return 0 if v is None and zero and not broken else v


def paracas_rows(k):
    """Runs of six-cord groups with one single cord between neighbours."""
    groups = [tuple(g) for _, g in groupby(sorted(main[k]), group[k].get)]
    runs = []
    for g in groups:
        if len(g) == 6:
            if runs and runs[-1][-1][0] + 7 == g[0]:
                runs[-1].append(g)
            else:
                runs.append([g])
    return runs


def rows_of(k):
    runs = paracas_rows(k) if k in PARACAS else [[tuple(range(n, n+6)) for n in run] for run in SANTA[k]]
    out = []
    for run in runs:
        out.append([])
        for g in run:
            if any(main[k][p][0] is not None for p in g):
                out[-1].append(g)
            else:
                out.append([])
    return [r for r in out if r]


# ---- Step 1. Do the account rules beat scrambled rows?

def gate_score(k, zero, scramble, rng):
    """Exact equalities per rule, on the data (scramble None) or on one shuffle."""
    sent, got, links = [], [], []
    for run in rows_of(k):
        base = len(sent)
        for g in run:
            c = [amount(k, p, zero) for p in g]
            s = [side(k, p) for p in g]
            sent.append((c[1], c[3], (c[2], c[4], c[5])))
            got.append([None if c[j] is None else c[j] + s[j] for j in (1, 3, 4)])
        lags = range(1, 6) if k in ("UR087", "UR092") else (1,)
        links.append((base, len(run), lags))
    lags = links[0][2]

    def score(order, amounts):
        best = (0, 0, 0)
        for lag in lags:
            hits = [0, 0, 0]
            for base, n, _ in links:
                for i in range(base, base+n-lag):
                    a, b, _ = sent[order[i]]
                    x, y, z = sent[amounts[i]][2]
                    u, v, w = got[order[i+lag]]
                    hits[0] += None not in (a, x, u) and a+x == u
                    hits[1] += None not in (b, y, v) and b+y == v
                    hits[2] += None not in (z, w) and z == w
            best = max(best, tuple(hits), key=sum)
        return best

    same = list(range(len(sent)))
    yield score(same, same)
    # Paracas runs are short, so its rows move within the khipu. Santa rows stay in their section.
    blocks = [same] if k in PARACAS else [same[b:b+n] for b, n, _ in links]
    while True:
        order = []
        for b in blocks:
            order += rng.sample(b, len(b))
        yield score(order, order) if scramble == "rows" else score(same, order)


def gate():
    for zero in (False, True):
        print("\nKnotless unbroken cords", "count as 0" if zero else "left out")
        for scramble in ("rows", "amounts"):
            print("Scramble:", scramble)
            pooled = {}
            for k in (*PARACAS, *SANTA):
                draws = gate_score(k, zero, scramble, random.Random(f"{SEED} {k} {scramble}"))
                pooled[k] = [next(draws) for _ in range(SHUFFLES+1)]
            for label, ks in [*((k, [k]) for k in pooled), ("Paracas", PARACAS), ("Santa", list(SANTA))]:
                sums = [tuple(map(sum, zip(*t))) for t in zip(*(pooled[k] for k in ks))]
                total, a_only = [sum(s) for s in sums], [s[0] for s in sums]
                print(f"  {label:8} A,B,C {sums[0]} total {total[0]:3} expected {sum(total[1:])/SHUFFLES:5.1f}"
                      f" p {sum(t >= total[0] for t in total)/len(total):.4f}"
                      f" | A alone expected {sum(a_only[1:])/SHUFFLES:4.1f} p {sum(t >= a_only[0] for t in a_only)/len(total):.4f}")


# ---- Step 2. The same arithmetic on other khipus, whatever the positions.

# Copies, one object recorded twice, and khipus kept or tied together. From 14_copias.
FAMILIES = [set(f.split()) for f in (
    "UR118 UR119 UR125", "UR087 UR088 UR089 UR090 UR091 UR092", "HP055 UR1084", "UR1175 UR233 UR232",
    "KH0049 UR122 HP036 AS038", "UR053A UR053B UR053C UR053D UR053E", "UR006 UR009 UR021", "UR063 UR064 UR066 UR067 UR068 UR073",
    "UR1114 UR1123", "UR1118 UR218", "MM008 MM015 MM016 UR212 UR1131", "QU002 UR137", "AS159 AS173", "UR255 UR267A",
    "KH0033 UR044", "AS125 UR247", "UR1107 UR237", "AS128 QU013", "UR113 UR271", "MM019 UR131C")]


def layouts(k):
    """Every row width with at least six rows: (width, rows, neighbouring row indices)."""
    groups = [list(g) for _, g in groupby(sorted(main[k]), group[k].get)]
    for w in range(3, 13):
        rows, links, last = [], [], False
        for g in groups:
            if len(g) == 1:
                continue
            for i in range(0, len(g)-w+1, w):
                row = g[i:i+w]
                if any(main[k][p][0] is not None for p in row):
                    if last:
                        links.append((len(rows)-1, len(rows)))
                    rows.append(row)
                    last = True
                else:
                    last = False
            last = last and len(g) >= w and len(g) % w == 0
        if len(rows) >= 6 and len(links) >= 5:
            yield w, rows, links


def tail(hits, n, q):
    return -log10(max(1e-300, sum(comb(n, m) * q**m * (1-q)**(n-m) for m in range(hits, n+1))))


def tables(k, kind):
    """For each layout, which position pairs satisfy the equation for which rows."""
    out = []
    for w, rows, links in layouts(k):
        c = [[main[k][p][0] for p in row] for row in rows]
        got = [[v and v + side(k, p) for v, p in zip(vs, row)] for vs, row in zip(c, rows)]
        where = [defaultdict(list) for _ in rows]
        for r, vs in enumerate(c):
            for j, v in enumerate(vs):
                if v:
                    where[r][v].append(j)

        def match(r, s, u, w=w, c=c, got=got, where=where):
            """add: c[r][i] + c[u][j] = got[s][i]. carry: c[u][j] = got[s][i]. Both need i != j."""
            return [(i, j) for i in range(w) if got[s][i] and (kind == "carry" or c[r][i])
                    for j in where[u].get(got[s][i] - (c[r][i] if kind == "add" else 0), ()) if i != j]

        n = len(rows)
        whole = {(r, s): match(r, s, r) for r in range(n) for s in range(n) if r != s}
        out.append((w, n, links, match, whole, rates(whole)))
    return out


def rates(table):
    return {key: m/len(table) for key, m in Counter(x for v in table.values() for x in v).items()}


def search_one(job):
    """One khipu, one equation, one batch of shuffles: how many reach the real score under each scramble."""
    k, kind, batch, count = job
    if (k, kind) not in kept:
        kept.clear()
        kept[k, kind] = tables(k, kind)
    found, cache, tallies, label = kept[k, kind], {}, [], None
    if not found:
        return None
    # Each case: the row pairs that are neighbours, a table of matches and its base rates.
    for scramble in ("rows", "amounts"):
        cases = []
        for w, n, links, match, whole, rate in found:
            for step in (1, -1):
                pairs = links if step == 1 else [(b, a) for a, b in links]
                if scramble == "amounts":
                    whole = {(t, u): match(r, s, u) for t, (r, s) in enumerate(pairs) for u in range(n)}
                    rate = rates(whole)
                cases.append((w, step, n, pairs, whole, rate))

        def top(case, order):
            w, step, n, pairs, table, rate = case
            hits = Counter()
            for t, (r, s) in enumerate(pairs):
                got = table[(order[r], order[s]) if scramble == "rows" else (t, order[r])]
                if got:
                    hits.update(got)
            high = (0, 0, None)
            for key, m in hits.items():
                if m >= 3:
                    args = m, len(pairs), rate[key]
                    if args not in cache:
                        cache[args] = tail(*args)
                    high = max(high, (cache[args], m, key))
            return high

        (score, m, key), i = max(((top(c, range(c[2])), i) for i, c in enumerate(cases)), key=lambda t: t[0][0])
        if not key:
            return k, kind, batch, [(1, 1)] * 2, None
        w, step, n, pairs, _, rate = cases[i]
        label = label or (w, step, key[0]+1, key[1]+1, m, len(pairs), rate[key]*len(pairs))
        rng, above, done = random.Random(f"{SEED} {k} {kind} {scramble} {batch}"), 0, 0
        while done < count and above < 20:
            done += 1
            above += any(top(c, rng.sample(range(c[2]), c[2]))[0] >= score for c in cases)
        tallies.append((above, done))
        if above >= 20:
            return k, kind, batch, tallies * (2 // len(tallies)), label
    return k, kind, batch, tallies, label


kept = {}


def start():
    global main, sides, group, name
    main, sides, group, name = load()


def search():
    # 1,000 shuffles each. Only small p-values can matter after correction, so only those get 20,000.
    totals, labels = defaultdict(lambda: [[0, 0], [0, 0]]), {}
    with Pool(5, start) as pool:
        def run(jobs):
            for r in pool.imap_unordered(search_one, jobs):
                if r:
                    labels[r[0], r[1]] = r[4]
                    for total, (above, done) in zip(totals[r[0], r[1]], r[3]):
                        total[0] += above
                        total[1] += done
        run([(k, kind, 0, 1000) for kind in ("add", "carry") for k in sorted(main, key=lambda k: -len(main[k]))])
        close = [key for key, t in totals.items() if all((a+1)/(d+1) <= (.02 if key[1] == "add" else .005) for a, d in t)]
        run([(*key, batch, 1900) for batch in range(1, 11) for key in close])
    out = [(*key, *((a+1)/(d+1) for a, d in t), labels[key]) for key, t in totals.items()]
    print("\nKhipus with a usable layout", len(out) // 2)
    out.sort(key=lambda r: (max(r[2:4]), r[0]))
    seen, ranked = [], []
    for r in out:
        family = r[1], next((f for f in FAMILIES if r[0] in f), {r[0]})
        if family not in seen:
            seen.append(family)
            ranked.append(r)
    m = len(ranked)
    passed = max((i for i, r in enumerate(ranked, 1) if max(r[2:4]) <= .05*i/m), default=0)
    print("Tests, one per family and equation", m, "passing BH 5%", passed)
    for r in out:
        if max(r[2:4]) < .05:
            print(f"  {r[0]:7} {name[r[0]]:7} {r[1]:5} p rows {r[2]:.5f} amounts {r[3]:.5f}",
                  "width %d step %+d balance/receiver %d amount/sender %d hits %d of %d expected %.2f" % r[4],
                  "PASS" if r in ranked[:passed] else "" if r in ranked else "same family")


# ---- Step 3. Roles from arithmetic alone.

USED = ("UR118", "UR119", "UR087", "UR089", "UR090", "UR091")
ROLES = "first", "balance A", "added A", "balance B", "added B", "carried"
PAIRS = {frozenset(c): i for i, c in enumerate(combinations(range(6), 2))}
# Each order lists which cord takes each role. Sending needs (first, {A, a}, {B, b}, C), receiving (first, A, B, b).
ORDERS = list(permutations(range(6)))
SEND = {o: (o[0], PAIRS[frozenset(o[1:3])], PAIRS[frozenset(o[3:5])], o[5]) for o in ORDERS}
GET = {o: (o[0], o[1], o[3], o[4]) for o in ORDERS}
SENDS, GETS = sorted(set(SEND.values())), sorted(set(GET.values()))


def cost(a, b, blank):
    return blank if a is None or b is None else log2(1 + abs(a-b))


def margins(run, blank):
    """run: rows of six (amount, side sum). For every row and cord, the least total cost in each role."""
    links = []
    for x, y in zip(run, run[1:]):
        send = [v for v, _ in x]
        got = [None if v is None else v+s for v, s in y]
        sums = [None if None in (send[a], send[b]) else send[a]+send[b] for a, b in map(sorted, PAIRS)]
        links.append(([[cost(a, v, blank) for v, _ in y] for a in send],
                      [[cost(a, v, blank) for v in got] for a in sums], [[cost(a, v, blank) for v in got] for a in send]))
    n = len(run)
    ahead, behind = [dict.fromkeys(GETS, 0) for _ in run], [dict.fromkeys(SENDS, 0) for _ in run]

    def through(costs, orders, other):
        out = {}
        for o in ORDERS:
            key = orders[o]
            c = costs[other[o]]
            if c < out.get(key, 1e9):
                out[key] = c
        return list(out.items())

    for i in range(1, n):
        first, both, carry = links[i-1]
        source = through(ahead[i-1], SEND, GET)
        for g in GETS:
            f, a, b, c = g
            ahead[i][g] = min(t + first[s[0]][f] + both[s[1]][a] + both[s[2]][b] + carry[s[3]][c] for s, t in source)
    for i in range(n-2, -1, -1):
        first, both, carry = links[i]
        target = through(behind[i+1], GET, SEND)
        for s in SENDS:
            f, a, b, c = first[s[0]], both[s[1]], both[s[2]], carry[s[3]]
            behind[i][s] = min(t + f[g[0]] + a[g[1]] + b[g[2]] + c[g[3]] for g, t in target)
    out = []
    for i in range(n):
        least = [[1e9]*6 for _ in range(6)]
        for o in ORDERS:
            t = ahead[i][GET[o]] + behind[i][SEND[o]]
            for role, cord in enumerate(o):
                if t < least[cord][role]:
                    least[cord][role] = t
        out.append(least)
    return out


def runs_of(k):
    """Runs of neighbouring rows, at least two rows long."""
    runs = []
    for run in rows_of(k):
        runs += [run[i::4] for i in range(4)] if k == "UR087" else [run]
    return [r for r in runs if len(r) > 1]


def blank_cost(k):
    cords = [p for run in runs_of(k) for g in run for p in g if main[k][p][0] is not None]
    rng = random.Random(f"{SEED} {k} blank")
    return sum(cost(main[k][rng.choice(cords)][0], main[k][rng.choice(cords)][0], 0) for _ in range(2000)) / 2000


def data(k, run):
    return [[(main[k][p][0], side(k, p)) for p in g] for g in run]


def simulate(k, rng):
    """Accounts that obey the rules in catalogue order, with the real amounts, side cords and sizes of miss."""
    misses = {1: [], 3: [], 4: []}
    real = [data(k, run) for run in runs_of(k)]
    for run in real:
        for x, y in zip(run, run[1:]):
            for r, parts in ((1, (1, 2)), (3, (3, 4)), (4, (5,))):
                if y[r][0] is not None and all(x[j][0] is not None for j in parts):
                    misses[r].append(y[r][0] + y[r][1] - sum(x[j][0] for j in parts))
    for run in real:
        fake = [list(run[0])]
        for y in run[1:]:
            x, y = fake[-1], list(y)
            for r, parts in ((1, (1, 2)), (3, (3, 4)), (4, (5,))):
                if y[r][0] is not None and all(x[j][0] is not None for j in parts):
                    y[r] = max(0, sum(x[j][0] for j in parts) - y[r][1] + rng.choice(misses[r])), y[r][1]
            fake.append(y)
        yield fake


def calls(least):
    """(best role, margin) for each cord of a row."""
    for costs in least:
        ranked = sorted(range(6), key=costs.__getitem__)
        yield ranked[0], costs[ranked[1]] - costs[ranked[0]]


def one_row(run, blank):
    """The same margins, with each row reordered alone between neighbours in catalogue order."""
    out = []
    for i, row in enumerate(run):
        fits = [[0]*6 for _ in range(6)]        # fits[role][cord]: costs that depend on one cord
        both = {1: [0]*15, 3: [0]*15}           # costs of the sums A + a and B + b, by pair of cords
        send = [v for v, _ in row]
        got = [None if v is None else v+s for v, s in row]
        if i:
            c = [v for v, _ in run[i-1]]
            sums = {1: None if None in c[1:3] else c[1]+c[2], 3: None if None in c[3:5] else c[3]+c[4], 4: c[5]}
            for cord in range(6):
                fits[0][cord] += cost(c[0], send[cord], blank)
                for role, amount_in in sums.items():
                    fits[role][cord] += cost(amount_in, got[cord], blank)
        if i+1 < len(run):
            after = run[i+1]
            want = {r: None if after[r][0] is None else sum(after[r]) for r in (1, 3, 4)}
            for cord in range(6):
                fits[0][cord] += cost(send[cord], after[0][0], blank)
                fits[5][cord] += cost(send[cord], want[4], blank)
            for pair, n in PAIRS.items():
                x, y = (send[c] for c in pair)
                for r in (1, 3):
                    both[r][n] = cost(None if None in (x, y) else x+y, want[r], blank)
        least = [[1e9]*6 for _ in range(6)]
        for o in ORDERS:
            _, a, b, _ = SEND[o]
            t = sum(fits[role][cord] for role, cord in enumerate(o)) + both[1][a] + both[3][b]
            for role, cord in enumerate(o):
                if t < least[cord][role]:
                    least[cord][role] = t
        out.append(least)
    return out


def simulate_one(job):
    """(true role, called role, margin, position) for every cord of one simulated khipu."""
    k, i, method = job
    rng, blank, out = random.Random(f"{SEED} {k} sim {i}"), blank_cost(k), []
    for run in simulate(k, rng):
        truth = [list(range(6)) for _ in run]
        if method == "one row":
            for row, t in zip(run, truth):
                if rng.random() < .1:
                    a, b = rng.sample(range(6), 2)
                    row[a], row[b], t[a], t[b] = row[b], row[a], t[b], t[a]
        for t, least in zip(truth, METHODS[method](run, blank)):
            out += [(t[j], role, gap, j) for j, (role, gap) in enumerate(calls(least))]
    return k, method, out


def roles_one(job):
    k, method = job
    blank = blank_cost(k)
    return k, method, [(p, j, role, gap) for run in runs_of(k) for g, least in zip(run, METHODS[method](data(k, run), blank))
                       for j, (p, (role, gap)) in enumerate(zip(g, calls(least)))]


METHODS = {"blind": margins, "one row": one_row}


def assign(show=True):
    """Roles from arithmetic: {khipu: {cord: (position, role or None, margin)}}. Positions and roles count from 0."""
    say = print if show else lambda *a: None
    with Pool(5, start) as pool:
        fake = pool.map(simulate_one, [(k, i, m) for m, n in (("blind", 4), ("one row", 20)) for i in range(n) for k in USED], chunksize=1)
        real = pool.map(roles_one, [(k, m) for m in METHODS for k in USED], chunksize=1)
    out = {k: {p: [j, set(), 0] for p, j, _, _ in cords} for k, m, cords in real if m == "blind"}
    for method in METHODS:
        cords = [c for _, m, cs in fake for c in cs if m == method]
        say(f"\nMethod: {method}. Simulated accounts, clear cords by margin in bits")
        chosen = None
        for g in range(1, 13):
            clear = [c for c in cords if c[2] >= g]
            wrong = sum(c[0] != c[1] for c in clear) / max(1, len(clear))
            moved = [c[0] == c[1] for c in clear if c[1] != c[3]]
            say(f"  {g:2}: clear {len(clear)/len(cords):.3f}, wrong {wrong:.3f}, decisive {len(moved)}, of which right {sum(moved)}")
            if clear and wrong <= .05:
                chosen = g
                break
        say("  G =", chosen)
        for k, m, cs in real:
            if m == method:
                for p, j, role, gap in cs:
                    if gap >= chosen:
                        out[k][p][1].add(role)
                        out[k][p][2] = max(gap, out[k][p][2])
                        if j != role:
                            say(f"    {k} p{p} position {j+1} fits {ROLES[role]}, margin {gap:.1f}")
    return {k: {p: (j, next(iter(r)) if len(r) == 1 else None, gap) for p, (j, r, gap) in cords.items()} for k, cords in out.items()}


def roles():
    for k, cords in assign().items():
        clear = {p: c for p, c in cords.items() if c[1] is not None}
        print(f"{k} cords {len(cords)}, ties {len(cords)-len(clear)}, clear {len(clear)}, role = position {sum(j == r for j, r, _ in clear.values())}",
              "| by role", dict(Counter(ROLES[r] for _, r, _ in clear.values())),
              "| decisive", {f"p{p}": f"{j+1} fits {ROLES[r]}" for p, (j, r, _) in clear.items() if j != r})


# ---- Step 4. Do side-cord colours follow the role?

ARCHIVES = {"Paracas": ("UR118", "UR119"), "Santa": ("UR087", "UR089", "UR090", "UR091")}
KNOWN = {("UR118", 5), ("UR118", 70)}
# Share of simulated one-row calls that are right when role and position differ, by whole bits of margin.
RIGHT = {3: .25, 4: .38, 5: .59, 6: .89}
SIGNS = ("pair", "half", "differ", "mixed", "as parent", "own")


def tidy(c):
    return ":".join(sorted(re.split("[:-]", c)))


def read_signs(parent):
    """{sign: {(khipu, cord)}} for the cords that carry it, with the parent colours read from the master."""
    out = {s: set() for s in SIGNS}
    for k in USED:
        for run in runs_of(k):
            for g in run:
                for p in g:
                    cs = [c for *_, c in sides[k, p] if c]
                    if not cs:
                        continue
                    others = {tidy(c) for q in g if q != p for *_, c in sides[k, q] if c}
                    light = bool({"W:AB", "W:MB"} & set(cs))
                    for sign, there in (("pair", light and "W:KB" in cs), ("half", light), ("differ", len(set(map(tidy, cs))) > 1),
                                        ("mixed", any(re.search("[:-]", c) for c in cs)),
                                        ("as parent", tidy(parent[k, p]) in map(tidy, cs)), ("own", bool(set(map(tidy, cs)) - others))):
                        if there:
                            out[sign].add((k, p))
    return out


def exceed(table):
    """Exact chance of at least this many signs on the first kind of cord, with the signs dealt out inside each stratum."""
    dist, seen = {0: 1.0}, 0
    for a, m, b, n in table:                    # a of m on the first kind, b of n on the second
        seen += a
        ways = {x: comb(m, x)*comb(n, a+b-x)/comb(m+n, a+b) for x in range(max(0, a+b-n), min(m, a+b)+1)}
        new = defaultdict(float)
        for x, p in dist.items():
            for y, q in ways.items():
                new[x+y] += p*q
        dist = new
    return min(1, sum(p for x, p in dist.items() if x >= seen))


def contrast(cords, signed, x, y):
    """Is the sign commoner at position x than y, among cords with the same number of side cords on the same khipu?"""
    strata = defaultdict(lambda: [0, 0, 0, 0])
    for key, j, n in cords:
        if j in (x, y):
            cell = strata[key[0], min(n, 3)]
            cell[0 if j == x else 2] += key in signed
            cell[1 if j == x else 3] += 1
    return exceed([t for t in strata.values() if t[1] and t[3]])


def role_test(cords, signed):
    """p for a sign of amounts added (3 and 5 both above 2 and 4), of balances, and of position 3 alone (above 2, 4 and 5)."""
    return (max(contrast(cords, signed, x, y) for x in (2, 4) for y in (1, 3)),
            max(contrast(cords, signed, y, x) for x in (2, 4) for y in (1, 3)),
            max(contrast(cords, signed, 2, y) for y in (1, 3, 4)))


def decisive_test(table, signed, rng, draws=1000):
    """Log-odds for role over position on decisive cords, the larger p of two position-only references, and the power."""
    kin = defaultdict(list)                     # cords with side cords, by khipu and one or several side cords
    for key, j, r, gap in table:
        if sides[key] and key not in KNOWN:
            kin[key[0], min(2, len(sides[key]))].append((key, j, r, gap))
    kin = {g: cs for g, cs in kin.items() if any(r is not None and r != j for _, j, r, _ in cs)}
    places = {g: Counter(j for _, j, r, _ in cs if r is None or r == j) for g, cs in kin.items()}

    def odds(marks):
        """Rates by position come from cords that are not decisive, drawn towards the group's own rate by two extra cords."""
        total, cases = 0, []
        for group_, cs in kin.items():
            at = Counter(j for key, j, r, _ in cs if marks[key] and (r is None or r == j))
            whole = (.5 + sum(at.values())) / (1 + sum(places[group_].values()))
            rate = [(at[j] + 2*whole) / (places[group_][j] + 2) for j in range(6)]
            for key, j, r, gap in cs:
                if r is not None and r != j:
                    right = RIGHT[min(6, int(gap))]
                    a, b = rate[j], right*rate[r] + (1-right)*rate[j]
                    cases.append((a, b))
                    total += log2(b/a) if marks[key] else log2((1-b)/(1-a))
        return total, cases

    marks = {key: key in signed for cs in kin.values() for key, *_ in cs}
    real, cases = odds(marks)
    drawn = [sorted(sum(log2(b/a) if rng.random() < c[world] else log2((1-b)/(1-a)) for c in cases for a, b in [c])
                    for _ in range(draws)) for world in (0, 1)]
    mixed = []
    for _ in range(draws):
        new = {}
        for cs in kin.values():
            keys = [key for key, *_ in cs]
            new.update(zip(keys, rng.sample([marks[key] for key in keys], len(keys))))
        mixed.append(odds(new)[0])
    p = max(sum(x >= real - 1e-9 for x in ref) / draws for ref in (drawn[0], mixed))
    return real, p, sum(x > max(drawn[0][int(.95*draws)], sorted(mixed)[int(.95*draws)]) + 1e-9 for x in drawn[1]) / draws


def fit_rows():
    """Position 3 cords on Paracas with the miss of equation A, leaving out the row of the known exception p70."""
    out = []
    for k in PARACAS:
        for run in runs_of(k):
            for x, y in zip(run, run[1:]):
                a, b, c = main[k][x[1]][0], main[k][x[2]][0], main[k][y[1]][0]
                if None not in (a, b, c) and 70 not in x + y:
                    out.append(((k, x[2]), log2(1 + abs(a+b-c-side(k, y[1])))))
    return out


def fit_test(rows, signed, rng, draws=10_000):
    """Within position 3: does equation A fit better where the sign is present? Signs move between rows of one khipu."""
    def gap(marks):
        a, b = [m for (_, m), s in zip(rows, marks) if s], [m for (_, m), s in zip(rows, marks) if not s]
        return sum(b)/len(b) - sum(a)/len(a) if a and b else 0

    marks = [key in signed for key, _ in rows]
    cut = sum(key[0] == PARACAS[0] for key, _ in rows)
    real, above = gap(marks), 0
    for _ in range(draws):
        above += gap(rng.sample(marks[:cut], cut) + rng.sample(marks[cut:], len(marks)-cut)) >= real
    return real, (above+1)/(draws+1)


def tables_for_tests():
    called = assign(show=False)
    table = [((k, p), j, r, gap) for k in USED for p, (j, r, gap) in called[k].items()]
    odd = {key for key, j, r, _ in table if r is not None and r != j} | KNOWN
    cords = {a: [(key, j, len(sides[key])) for key, j, *_ in table if key[0] in ks and sides[key] and key not in odd]
             for a, ks in ARCHIVES.items()}
    return table, cords


def plant():
    """Hide signs of known behaviour in the real layout. Can the tests find them, and tell role from position?"""
    table, cords = tables_for_tests()
    rng, draws = random.Random(f"{SEED} plant"), 400
    print("\nDecisive cords", {f"{k} p{p}": (j+1, r+1, round(gap, 1)) for (k, p), j, r, gap in table if r is not None and r != j})
    worlds = {"follows role (3 and 5)": (2, 4), "follows position 3 only": (2,)}
    for need in (1, 2):
        for world, where in worlds.items():
            for strong, weak in ((.85, .05), (.6, .2)):
                found = Counter()
                for _ in range(draws):
                    small = {}
                    for a in ARCHIVES:
                        signed = {key for key, j, n in cords[a] if n >= need and rng.random() < (strong if j in where else weak)}
                        small[a], _, third = role_test(cords[a], signed)
                        found[a] += small[a] < .05/12
                        found[a, "third"] += third < .05
                    found["either, then the other"] += min(small.values()) < .05/12 and max(small.values()) < .05
                print(f"Role test, sign needs {need} side cord(s), {world}, rates {strong}/{weak}: passes",
                      {a: found[a]/draws for a in (*ARCHIVES, "either, then the other")},
                      "| position 3 alone passes", {a: found[a, "third"]/draws for a in ARCHIVES})
    for world in ("role", "position"):
        hits = 0
        for _ in range(200):
            signed = set()
            for key, j, r, gap in table:
                true = r if world == "role" and r is not None and r != j and rng.random() < RIGHT[min(6, int(gap))] else j
                if sides[key] and rng.random() < (.8 if true == 2 else .02):
                    signed.add(key)
            hits += decisive_test(table, signed, rng, 200)[1] < .05
        print(f"Decisive cords, sign on 80% of amounts added to A that have side cords, {world} world: passes {hits/200:.2f}")
    rows = fit_rows()
    middle = sorted(m for _, m in rows)[len(rows)//2]
    for high, low in ((.9, .3), (.8, .5), (.6, .6)):
        hits = sum(fit_test(rows, {key for key, m in rows if rng.random() < (high if m < middle else low)}, rng, 400)[1] < .05 for _ in range(300))
        print(f"Within position 3, {len(rows)} rows, sign on {high} of good fits and {low} of bad ones: passes {hits/300:.2f}")


def colour():
    parent = {}
    with MASTER.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["kfg_id"] in USED and r["tipo"] == "p" and r["nivel"] == "0":
                parent[r["kfg_id"], int(r["cuerda"][1:])] = r["color"]
    signs = read_signs(parent)
    table, cords = tables_for_tests()
    rng = random.Random(f"{SEED} colour")
    for a in ARCHIVES:
        print(f"\n{a}: cords with the sign / cords with side cords, by position 2, 3, 4, 5 (two or more side cords in brackets)")
        ps = {}
        for s in SIGNS:
            cells = []
            for x in (1, 2, 3, 4):
                here = [(key in signs[s], n) for key, j, n in cords[a] if j == x]
                cells.append(f"{sum(m for m, _ in here)}/{len(here)} ({sum(m for m, n in here if n > 1)}/{sum(n > 1 for _, n in here)})")
            ps[s, "added"], ps[s, "balance"], third = role_test(cords[a], signs[s])
            pairs = {f"{x+1}>{y+1}": round(contrast(cords[a], signs[s], x, y), 4) for x, y in ((2, 1), (2, 3), (4, 1), (4, 3), (2, 4), (3, 1))}
            print(f"  {s:9}", *cells, f"| added p {ps[s, 'added']:.3f} balance p {ps[s, 'balance']:.3f} position 3 alone p {third:.3f} | single contrasts {pairs}")
        ranked, high = sorted(ps, key=ps.get), 0
        for i, key in enumerate(ranked[:3]):
            high = max(high, min(1, ps[key]*(len(ps)-i)))
            print("   Holm", key, round(high, 3))
    print("\nDecisive cords: log2 odds for role over position, p if position is all that matters, power")
    for s in SIGNS:
        print(f"  {s:9}", "%.2f p %.3f power %.2f" % decisive_test(table, signs[s], rng),
              [f"{k} p{p} {j+1}->{r+1}" for (k, p), j, r, _ in table if r is not None and r != j and (k, p) in signs[s]])
    rows = fit_rows()
    print("\nWithin position 3 on Paracas: better fit of equation A where the sign is present, in bits")
    for s in SIGNS:
        print(f"  {s:9} on {sum(key in signs[s] for key, _ in rows)} of {len(rows)}", "difference %.2f p %.4f" % fit_test(rows, signs[s], rng))
    print("\nDescription only. Paracas sixes and eights where the largest main cord is not fourth or the pair is not third")
    for k in PARACAS:
        for g in (tuple(g) for _, g in groupby(sorted(main[k]), group[k].get)):
            if len(g) in (6, 8):
                big = max(range(len(g)), key=lambda j: main[k][g[j]][0] or 0) + 1
                pair = [j+1 for j, p in enumerate(g) if any(c in ("W:AB", "W:MB") for *_, c in sides[k, p]) and any(c == "W:KB" for *_, c in sides[k, p])]
                if big != 4 or pair not in ([], [3]):
                    print(f"  {k} p{g[0]} width {len(g)}: largest {big}, pair {pair}")


STAGES = {"gate": gate, "search": search, "roles": roles, "plant": plant, "colour": colour}
# >>> Added after the colour run. Without this block the file matches FROZEN.sha256.
def after():
    """Follow-up on W:AB / W:MB: every khipu, a longer list of six-cord khipus, and how common the colours are."""
    global main, sides, group, name
    main, sides, group, name = load(colour=True)
    light = {(k, p) for (k, p), cs in sides.items() if any(c in ("W:AB", "W:MB") for *_, c in cs)}
    for a in ("Paracas", "Santa", "both"):
        ks = [k for b in ARCHIVES for k in ARCHIVES[b] if a in (b, "both")]
        cords = [((k, p), j, len(sides[k, p])) for k in ks for run in runs_of(k) for g in run for j, p in enumerate(g) if sides[k, p] and (k, p) not in KNOWN]
        print(f"\n{a}, half of the pair on position 3 against 2, 4 and 5, exact p:", *(f"{contrast(cords, light, 2, y):.1e}" for y in (1, 3, 4)))
    # Six-cord khipus that Bonilla lists as having the format without the running account.
    print("\nGroups of six: cords with half of the pair / with side cords by position, and the account rules")
    for k in (*PARACAS, "UR087", "UR088", "UR089", "UR090", "UR091", "UR198", "AS044", "AS006", "QU014", "QU009"):
        if k in SANTA or k in PARACAS:
            rows = [g for run in rows_of(k) for g in run]
        else:
            rows = next((rows for w, rows, _ in layouts(k) if w == 6), [])
        c = [[main[k][p][0] for p in g] for g in rows]
        got = [[v and v + side(k, p) for v, p in zip(vs, g)] for vs, g in zip(c, rows)]

        def hits(order):
            n = 0
            for i, j in zip(order, order[1:]):
                x, y = c[i], got[j]
                n += (None not in (x[1], x[2], y[1]) and x[1]+x[2] == y[1]) + (None not in (x[3], x[4], y[3]) and x[3]+x[4] == y[3])
                n += None not in (x[5], y[4]) and x[5] == y[4]
            return n

        rng, order = random.Random(f"{SEED} {k} after"), list(range(len(rows)))
        real, null = hits(order), [hits(rng.sample(order, len(order))) for _ in range(5000)]
        cells = [f"{sum((k, g[j]) in light for g in rows)}/{sum(bool(sides[k, g[j]]) for g in rows)}" for j in range(6)]
        print(f"  {k:7} {name[k]:7} rows {len(rows):2} |", *cells, f"| next-row equalities {real}, expected {sum(null)/5000:.1f}, p {(1+sum(x >= real for x in null))/5001:.4f}")
    family = {"UR118", "UR119", *SANTA}
    rest = [c for (k, _), cs in sides.items() if k not in family for *_, c in cs if c]
    print("\nThe row that UR118 and QU014 share: amount, then side cords")
    for k, n in (("UR118", 104), ("QU014", 21)):
        print(f"  {k}", *((main[k][p][0], [(v, c) for v, _, c in sides[k, p]]) for p in range(n, n+6)))
    print("\nOther khipus: side cords in W:AB or W:MB", sum(c in ("W:AB", "W:MB") for c in rest), "of", len(rest),
          "on", len({k for k, _ in light} - family), "khipus")


STAGES["after"] = after
if not sys.argv[1:]:
    sys.argv += STAGES
# <<<
if __name__ == "__main__":
    main, sides, group, name = load(colour="colour" in sys.argv[1:])
    for stage in sys.argv[1:] or STAGES:
        STAGES[stage]()
