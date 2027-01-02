"""Sample and statistics for "does an amount follow its colour or its place?" (see RULES.md)."""
import sqlite3, re, os, math, random, collections, itertools

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'khipu.db')

def load():
    """khipus: id -> list of groups, each a list of cords (colour, broken, id); khipu_main rows; amount of each cord."""
    c = sqlite3.connect(DB)
    col = {}
    for cid, full, code in c.execute('select CORD_ID, FULL_COLOR, COLOR_CD_1 from ascher_cord_color '
                                     'where PCORD_FLAG=0 order by COLOR_RANGE desc, color_id desc'):
        col[cid] = re.sub(r'\([^)]*\)', '', full or code or '').strip()
    g = collections.defaultdict(dict)
    for k, cid, cl, cluster, term in c.execute(
            'select KHIPU_ID, CORD_ID, CORD_CLASSIFICATION, CLUSTER_ID, TERMINATION from cord where CORD_LEVEL=1 '
            'order by KHIPU_ID, CORD_ORDINAL, CORD_ID'):
        if (cl or '') not in ('T', 'K', 'M') and cluster is not None:
            g[k].setdefault(cluster, []).append((col.get(cid, ''), term == 'B', cid))
    amount = collections.Counter()
    for cid, v in c.execute('select CORD_ID, knot_value_type from knot'):
        amount[cid] += v or 0
    c.row_factory = sqlite3.Row
    main = {r['KHIPU_ID']: dict(r) for r in c.execute('select * from khipu_main')}
    return {k: list(v.values()) for k, v in g.items()}, main, amount

def family(k, main):
    m = main.get(k, {})
    p = re.sub(r'[?"]', '', m.get('PROVENANCE') or '').strip().lower()
    if p not in ('', 'unknown'):
        return p
    mu = (m.get('MUSEUM_NAME') or '').replace('"', '').strip().lower()
    return 'museum: ' + mu if mu not in ('', 'unknown') else 'khipu %d' % k

def template(groups, minimum=3):
    seqs = [tuple(c[0] for c in g) for g in groups]
    n = collections.Counter(s for s in seqs if len(s) >= 3 and len(set(s)) == len(s) and '' not in s)
    n = {s: v for s, v in n.items() if v >= minimum}
    return max(n, key=lambda s: (n[s] * len(s), s)) if n else None

def structure(groups, main, k, minimum=3, keep_broken=False):
    """Regular groups and informative irregular groups of one khipu, or None."""
    T = template(groups, minimum)
    if T is None:
        return None
    ix = {x: i for i, x in enumerate(T)}
    regular, irregular = [], []
    for g in groups:
        s = tuple(c[0] for c in g)
        if s == T:
            regular.append([None if c[1] and not keep_broken else c[2] for c in g])
            continue
        inside = [x for x in s if x in ix]
        if len(set(inside)) < 2 or len(set(inside)) != len(inside):
            continue
        cells = [(j, ix[c[0]], c[2]) for j, c in enumerate(g)
                 if c[0] in ix and j < len(T) and (keep_broken or not c[1])]
        if len(cells) < 2 or all(j == i for j, i, _ in cells):
            continue
        order = [ix[x] for x in inside]
        kind = 'swap' if order != sorted(order) else 'skip' if len(inside) == len(s) else \
               'add' if len(inside) == len(T) else 'skip+add'
        irregular.append(dict(cells=cells, kind=kind))
    if not irregular:
        return None
    return dict(k=k, fam=family(k, main), T=T, regular=regular, irregular=irregular,
                rec=re.match('[A-Za-z]*', main[k].get('INVESTIGATOR_NUM') or '').group().upper())

def sample(khipus, main, minimum=3, keep_broken=False, kinds=None):
    out = []
    for k in sorted(khipus):
        s = structure(khipus[k], main, k, minimum, keep_broken)
        if s and kinds:
            s['irregular'] = [g for g in s['irregular'] if g['kind'] in kinds]
        if s and s['irregular']:
            out.append(s)
    return out

def centred(v):
    m = sum(v) / len(v)
    return [x - m for x in v]

def columns(rows, K):
    """Column effects and residual variance from rows of log amounts (None = cord left out)."""
    dev = []
    for r in rows:
        have = [v for v in r if v is not None]
        if len(have) >= 2:
            m = sum(have) / len(have)
            dev.append([None if v is None else v - m for v in r])
    mu = []
    for a in range(K):
        v = [d[a] for d in dev if d[a] is not None]
        mu.append(sum(v) / len(v) if v else 0.0)
    e = [d[a] - mu[a] for d in dev for a in range(K) if d[a] is not None]
    return mu, sum(x * x for x in e) / max(1, (len(dev) - 1) * (K - 1))

FLOOR = 0.04

def rows_of(x, mu, s2, cells, y):
    """Points (family, weight, y, colour column, place column), each centred within its group."""
    yc = centred(y)
    xc = centred([mu[i] for _, i, _ in cells])
    xp = centred([mu[j] for j, _, _ in cells])
    w = 1 / max(s2, FLOOR)
    return [(x['fam'], w, a, b, c) for a, b, c in zip(yc, xc, xp)]

def points(S, y):
    """y(cord id) -> log amount."""
    pts = []
    for x in S:
        rows = [[None if c is None else y(c) for c in r] for r in x['regular']]
        mu, s2 = columns(rows, len(x['T']))
        for g in x['irregular']:
            pts += rows_of(x, mu, s2, g['cells'], [y(c) for _, _, c in g['cells']])
    return pts

def slopes(pts):
    """Weighted least squares y = a colour + b place. Returns a, b."""
    cc = sum(w * c * c for _, w, _, c, _ in pts); pp = sum(w * p * p for _, w, _, _, p in pts)
    cp = sum(w * c * p for _, w, _, c, p in pts)
    cy = sum(w * c * v for _, w, v, c, _ in pts); py = sum(w * p * v for _, w, v, _, p in pts)
    d = cc * pp - cp * cp
    if d <= 1e-12 * cc * pp:  # added after the run: the two columns coincide (only in tiny side samples)
        return 0.0, 0.0
    return (cy * pp - py * cp) / d, (py * cc - cy * cp) / d

def sign_p(pts, which=0):
    """One-sided p for slope `which` (0 colour, 1 place) above zero: fit without it, then flip the sign of
    whole families of the score (every pattern up to 16 families, else 20000 random ones)."""
    t = [(f, w, v, (c, p)[which], (c, p)[1 - which]) for f, w, v, c, p in pts]
    oo = sum(w * o * o for _, w, _, _, o in t)
    b0 = sum(w * o * v for _, w, v, _, o in t) / oo
    g = sum(w * z * o for _, w, _, z, o in t) / oo
    s = collections.defaultdict(float)
    for f, w, v, z, o in t:
        s[f] += w * (z - g * o) * (v - b0 * o)
    s = [s[f] for f in sorted(s)]
    obs = sum(s) - 1e-12
    if len(s) <= 16:
        signs = itertools.product((1, -1), repeat=len(s)); n = 2 ** len(s)
    else:
        r = random.Random(7); n = 20000
        signs = ([r.choice((1, -1)) for _ in s] for _ in range(n))
    return sum(sum(a * b for a, b in zip(sg, s)) >= obs for sg in signs) / n

def placebo(S, y, a_obs, draws, seed):
    """Put each irregular pattern on a randomly chosen regular group (left out of the column means).
    Those amounts belong to their places, so the colour slope there shows what chance gives."""
    rng = random.Random(seed)
    cache = []
    for x in S:
        rows = [[None if c is None else y(c) for c in r] for r in x['regular']]
        loo = [columns(rows[:h] + rows[h + 1:], len(x['T'])) for h in range(len(rows))]
        cache.append((x, rows, loo))
    out = []
    for _ in range(draws):
        pts = []
        for x, rows, loo in cache:
            for g in x['irregular']:
                h = rng.randrange(len(rows))
                cells = [c for c in g['cells'] if rows[h][c[0]] is not None]
                if len(cells) >= 2:
                    pts += rows_of(x, *loo[h], cells, [rows[h][j] for j, _, _ in cells])
        out.append(slopes(pts)[0])
    return out, (1 + sum(v >= a_obs for v in out)) / (1 + draws)
