"""MM001 as a repeated form. Run: python studies/mm001-form/form.py form|sets|totals|rules ..."""
import csv
import random
import sys
from collections import Counter, defaultdict
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data/maestro_cuerdas.csv"
PLACES = ("head", "extra", "green", "yellow", "white-black", "brown", "green2", "dark", "end")
ACCOUNTS = {                                                    # pendant numbers, set from colours only; "-" is no cord
    "A1": ("1 - 2 3 - 4 5 6 7", "35 - 36 37 - 38 39 40 41", "70 71 72 73 - 74 75 76 77", "103 104 105 106 - 107 108 109 110",
           "142 - - 143 - 144 145 146 147", "185 - - 186 - - - 187 188", "224 - - 225 226 - 227 228 229"),
    "A2": ("", "", "", "", "148 - 149 150 151 152 153 154 155", "189 - 190 191 192 193 194 195 196", "230 - 231 232 233 234 235 236 237"),
    "X": ("8 - 9 - 10 11 12 13 14", "42 - 43 44 - 45 46 47 48", "78 - 79 80 - 81 82 83 84", "111 - 112 113 - 114 115 116 117",
          "156 - 157 158 - 159 160 161 162", "197 - 198 199 - 200 201 202 203", "238 - 239 240 - 241 242 243 244"),
    "B": ("21 - 22 23 - 24 25 26 27", "55 - 56 57 - 58 59 60 61", "90 91 92 93 94 95 96 97 98", "123 - 124 125 - 126 127 128 129",
          "168 - 169 170 - 171 172 173 174", "209 - 210 211 - 212 213 214 215", "250 - 251 252 - 253 254 255 256")}
MOTTLED = (15, 49, 85, 118, 163, 204, 245)
SETS = {"after X": ("16 17 18 19", "50 51 52 54", "86 87 88 89", "119 120 121 122", "164 165 166 167", "205 206 207 208", "246 247 248 249"),
        "after B": ("28 29 30 31", "62 63 64 65", "99 100 101 102", "130 131 132 133", "175 176 177 178", "216 217 218 219", "257 258 259 260"),
        "last": ("- 32 33 34", "66 67 68 69", "", "134 135 136 137", "179 180 181 182", "220 221 222 223", "261 262 263 264")}


def load():
    main, side = {}, defaultdict(int)
    with DATA.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["kfg_id"] != "MM001":
                continue
            if r["nivel"] == "0":
                main[int(r["cuerda"][1:])] = (int(float(r["valor"] or 0)), r["terminacion"] == "B", r["color"])
            else:
                side[int(r["cuerda"][1:].split("s")[0])] += int(float(r["valor"] or 0))
    return main, side


MAIN, SIDE = load()
cells = lambda s: [None if x == "-" else int(x) for x in s.split()]
number = lambda p: None if p is None or MAIN[p][1] else MAIN[p][0]          # broken cords have no number


def show(p):
    if p is None:
        return "."
    v, broken, _ = MAIN[p]
    return f"{v}{'~' if broken else ''}{'+'+str(SIDE[p]) if p in SIDE else ''}"


def form():
    used = Counter(p for v in ACCOUNTS.values() for s in v for p in cells(s) if p)+Counter(MOTTLED)+Counter(p for v in SETS.values() for s in v for p in cells(s) if p)
    print(len(used), "of", len(MAIN), "cords placed; twice:", [p for p, n in used.items() if n > 1], "left over:", [p for p in MAIN if p not in used])
    for i, place in enumerate(PLACES):
        print(f"  {place:12}", {a: dict(Counter(MAIN[cells(s)[i]][2].split("(")[0] for s in v if s and cells(s)[i]).most_common(4)) for a, v in ACCOUNTS.items()})
    print("Numbers, + side cords, ~ broken. Places:", ", ".join(PLACES))
    for c in range(7):
        for a, v in ACCOUNTS.items():
            if v[c]:
                print(f"  round {c+1} {a:2}", " | ".join(f"{show(p):>8}" for p in cells(v[c])), f"| mottled {show(MOTTLED[c])}" if a == "X" else "")
        print("          sets", "; ".join(f"{k}: "+" ".join(show(p) for p in cells(v[c])) for k, v in SETS.items() if v[c]))


def sets():
    """How often would the sets read 20 10 10 10 if this khipu's numbers were dealt out at random?"""
    rng, full = random.Random(1), [cells(s) for v in SETS.values() for s in v if s and "-" not in s]
    real = sum([MAIN[p][0] for p in s] == [20, 10, 10, 10] for s in full)
    tens = [sum(MAIN[s[i]][0] == (20, 10, 10, 10)[i] for s in full) for i in range(4)]
    ps, vs = list(MAIN), [v[0] for v in MAIN.values()]
    best = 0
    for _ in range(20000):
        rng.shuffle(vs)
        deal = dict(zip(ps, vs))
        best = max(best, sum([deal[p] for p in s] == [20, 10, 10, 10] for s in full))
    print(f"Whole sets {len(full)}; exactly 20 10 10 10: {real}; as expected in each place: {tens}; best of 20,000 random deals: {best}")
    print("Tens and twenties:", sum(v[0] in (10, 20) for v in MAIN.values()), "on the khipu,", sum(MAIN[p][0] in (10, 20) for s in full for p in s), "in the sets")


def totals():
    """Is the first cord of an account the sum of the others?"""
    rng = random.Random(2)
    for a in ("A1", "A2", "X", "B"):
        rows = [cells(s) for s in ACCOUNTS[a] if s]
        for name, extra in (("main cords", 0), ("with side cords", 1)):
            head = [MAIN[r[0]][0] for r in rows]
            rest = [sum(MAIN[p][0]+extra*SIDE.get(p, 0) for p in r[1:] if p) for r in rows]
            whole = [not any(MAIN[p][1] for p in r if p) for r in rows]
            hit = [h == s and h > 0 for h, s in zip(head, rest)]
            luck = sum(sum(h == s and h > 0 for h, s in zip(rng.sample(head, len(head)), rest)) >= max(1, sum(hit)) for _ in range(5000))/5000
            print(f"  {a:2} {name:16} first cord / sum of the others:", " ".join(f"{h}/{s}{'' if w else '~'}" for h, s, w in zip(head, rest, whole)), f"| exact {sum(hit)}, chance of one or as many {luck:.3f}")


def columns():
    """{name: seven numbers} for every place that exists in four or more rounds."""
    out = {}
    for a, v in ACCOUNTS.items():
        for i, place in enumerate(PLACES):
            ps = [cells(s)[i] if s else None for s in v]
            out[f"{a}.{place}"] = [number(p) for p in ps]
            out[f"{a}.{place}+side"] = [None if p is None or number(p) is None or p not in SIDE else number(p)+SIDE[p] for p in ps]
            out[f"{a}.{place}.side"] = [SIDE.get(p) if p else None for p in ps]
    out["mottled"], out["mottled.side"] = [number(p) for p in MOTTLED], [SIDE.get(p) for p in MOTTLED]
    return {k: v for k, v in out.items() if sum(x is not None for x in v) >= 4 and len({x for x in v if x}) > 1}


def exact(c):
    """Rounds in which x = y or x = y + z holds with every term above 0, for x this round or the next; best three rules."""
    names, best = list(c), []
    pairs = [((y,), c[y]) for y in names]+[((y, z), [None if p is None or q is None or not p or not q else p+q for p, q in zip(c[y], c[z])])
                                           for y, z in combinations(names, 2) if y.split("+")[0].split(".side")[0] != z.split("+")[0].split(".side")[0]]
    for x in names:
        for later in (0, 1):
            target = c[x][later:]
            for ys, v in pairs:
                if x in ys and not later:
                    continue
                if len(ys) == 1 and not later and (x.split("+")[0].split(".side")[0] == ys[0].split("+")[0].split(".side")[0] or x > ys[0]):
                    continue
                got = [(p, q) for p, q in zip(target, v) if p is not None and q]
                hit = [p for p, q in got if p == q]
                if len(hit) > 1:
                    best.append((len({h for h in hit}), len(hit), -len(got), x, later, ys))
    best.sort(reverse=True, key=lambda b: b[:3])
    return best[:6]


def shuffled(seed):
    rng, c = random.Random(seed), columns()
    fake = {}
    for k, v in c.items():
        at = [i for i, x in enumerate(v) if x is not None]
        w = list(v)
        for i, j in zip(at, rng.sample(at, len(at))):
            w[i] = v[j]
        fake[k] = w
    b = exact(fake)
    return b[0][0] if b else 0


def rules():
    c = columns()
    real = exact(c)
    print(len(c), "columns. Best rules by number of different amounts that fit exactly:")
    for d, h, n, x, later, ys in real:
        print(f"  {x}{' next round' if later else ''} = {' + '.join(ys)}: {h} of {-n}, {d} different")
    with Pool(6) as pool:
        fake = pool.map(shuffled, range(200), 5)
    print("Best in 200 khipus with the rounds shuffled inside each column:", dict(Counter(fake)), "p", (1+sum(f >= real[0][0] for f in fake))/201)


# >>> Added after the results
def ranks(v):
    return [sum(b < a for b in v)+(sum(b == a for b in v)-1)/2 for a in v]


def corr(x, y):
    at = [i for i in range(len(x)) if x[i] is not None and y[i] is not None]
    if len(at) < 5:
        return None
    a, b = ranks([x[i] for i in at]), ranks([y[i] for i in at])
    ma, mb = sum(a)/len(a), sum(b)/len(b)
    d = (sum((p-ma)**2 for p in a)*sum((q-mb)**2 for q in b))**.5
    return sum((p-ma)*(q-mb) for p, q in zip(a, b))/d if d else None


def after():
    from itertools import permutations
    from math import comb
    rng = random.Random(6)
    fourth = {k: [MAIN[cells(s)[3]][0] for s in v if s] for k, v in SETS.items()}
    third = [MAIN[cells(s)[2]][0] for v in SETS.values() for s in v if s]
    x, rest = fourth["after X"], fourth["after B"]+fourth["last"]
    a, b, n = sum(q == 10 for q in x), sum(q == 10 for q in rest), len(x)+len(rest)
    print(f"Fourth cord of the set: after X {x}; elsewhere {rest}. Is 10 in {a} of {len(x)} against {b} of {len(rest)}, p {sum(comb(a+b, i)*comb(n-a-b, len(x)-i) for i in range(a+1))/comb(n, len(x)):.5f}. Third cord is 10 in {third.count(10)} of {len(third)}")
    col = {acc: [[number(cells(s)[i]) for s in ACCOUNTS[acc]] for i in range(len(PLACES))] for acc in ("X", "B")}
    use = [i for i, q in enumerate(PLACES) if q not in ("extra", "white-black")]
    pairs = list(combinations(use, 2))
    both = lambda c: {(PLACES[i], PLACES[j]): (corr(c["X"][i], c["X"][j]) or 0)+(corr(c["B"][i], c["B"][j]) or 0) for i, j in pairs}
    real = both(col)
    top = sorted(real.items(), key=lambda q: -abs(q[1]))[:4]
    luck = []
    for _ in range(5000):
        luck.append(max(abs(v) for v in both({acc: [[v[i] for i in rng.sample(range(7), 7)] for v in c] for acc, c in col.items()}).values()))
    print("Places that rise and fall together over the rounds, X and B added (at most 2):", {" / ".join(k): round(v, 2) for k, v in top})
    print(f"  as strong for the best of all {len(pairs)} pairs with rounds shuffled in each place: p {(1+sum(l >= abs(top[0][1])-1e-9 for l in luck))/5001:.4f}")
    name = top[0][0]
    for acc in ("X", "B"):
        print("  ", acc, name, list(zip(*(col[acc][PLACES.index(q)] for q in name))))
    each = {PLACES[i]: corr(col["X"][i], col["B"][i]) for i in use}
    total = lambda o: sum(corr(col["X"][i], [col["B"][i][j] for j in o]) or 0 for i in use)
    t = total(range(7))
    al = [total(o) for o in permutations(range(7))]
    print("X against B in the same round:", {k: None if v is None else round(v, 2) for k, v in each.items()}, f"sum {t:.2f}, exact p {sum(v >= t-1e-9 for v in al)/len(al):.4f}")


def elsewhere():
    """The set and the order of colours on other khipus."""
    rows = defaultdict(list)
    with DATA.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "0" and r["tipo"] == "p":
                rows[r["kfg_id"] or r["kh_id"]].append((int(float(r["valor"] or 0)), r["color"].split("(")[0]))
    have = {k: sum([q[0] for q in v[i:i+4]] in ([20, 10, 10, 10], [10, 10, 10, 20]) for i in range(len(v)-3)) for k, v in rows.items()}
    print("20 10 10 10, either way, on:", {k: n for k, n in have.items() if n})
    kind = lambda c: "green" if "PG" in c or "GL" in c or "GG" in c else "white" if c == "W" else "yellow" if c.startswith("YB") else "brown" if c.startswith("AB") else "dark" if c in ("MB", "KB") else "other"
    want = ["white", "green", "yellow", "brown", "green", "dark", "white"]
    found = {}
    for k, v in rows.items():
        c = [kind(q[1]) for q in v]
        n = sum(sum(a == b for a, b in zip(c[i:i+7], o)) >= 6 for i in range(len(c)-6) for o in (want, want[::-1]))
        if n:
            found[k] = n
    print("Seven cords white, green, yellow, brown, green, dark, white, at most one different:", found)


def rounded():
    """Large whole numbers: which places hold only full tens? And UR190, which also has the set 20 10 10 10."""
    from math import comb
    big = lambda accs, places: [number(cells(s)[PLACES.index(q)]) for a in accs for s in ACCOUNTS[a] if s for q in places]
    first = [v for v in big(("A2", "X"), ("head",)) if v and v >= 20]
    middle = [v for v in big(("A1", "A2", "X", "B"), ("green", "yellow")) if v and v >= 20]
    later = [v for v in big(("A2", "X", "B"), ("brown", "green2", "dark", "end")) if v and v >= 20]
    tens = lambda v: sum(x % 10 == 0 for x in v)
    def fisher(u, w):
        a, k, n = tens(u), tens(u)+tens(w), len(u)+len(w)
        return sum(comb(k, i)*comb(n-k, len(u)-i) for i in range(a, min(k, len(u))+1))/comb(n, len(u))
    print("Numbers of 20 or more that are full tens:", f"first cord {tens(first)} of {len(first)} {first}; green and yellow {tens(middle)} of {len(middle)} {middle}; last four {tens(later)} of {len(later)} {later}")
    print(f"  green and yellow against first cord p {fisher(middle, first):.6f}, against the last four p {fisher(middle, later):.6f}")
    zero = [MAIN[p] for s in ACCOUNTS["A1"] for i, p in enumerate(cells(s)) if p and PLACES[i] in ("head", "white-black", "brown", "green2", "dark", "end")]
    print(f"First account of the round, all places but extra, green and yellow: {sum(v[0] == 0 for v in zero)} of {len(zero)} are 0, {sum(v[1] for v in zero)} of them broken")
    with DATA.open(encoding="utf-8-sig") as f:
        v = [(int(float(r["valor"] or 0)), r["color"], r["grupo"]) for r in csv.DictReader(f) if r["kfg_id"] == "UR190" and r["nivel"] == "0" and r["tipo"] == "p"]
    count = lambda n: sum(n[i:i+4] == [20, 10, 10, 10] for i in range(len(n)-3))
    n, rng = [x[0] for x in v], random.Random(3)
    print("UR190:", len(v), "cords, set found", count(n), "colours", [[x[1] for x in v[i:i+4]] for i in range(len(n)-3) if n[i:i+4] == [20, 10, 10, 10]], "commonest", Counter(n).most_common(5))
    print("  best of 5,000 random deals of its numbers:", max(count(rng.sample(n, len(n))) for _ in range(5000)))
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["form", "sets", "totals", "rules"]:
        {"form": form, "sets": sets, "totals": totals, "rules": rules, "after": after, "elsewhere": elsewhere, "rounded": rounded}[stage]()
