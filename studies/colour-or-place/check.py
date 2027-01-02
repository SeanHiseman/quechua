"""Second program, written from the text of RULES.md (numpy). `python check.py fake` uses the shuffled amounts.
Side checks 1-10 use the same definitions. Placebo draws are its own, so that p differs by chance."""
import sqlite3, re, sys, itertools, random
from pathlib import Path
import numpy as np
import pandas as pd
from shuffle import shuffled

db = str(Path(__file__).resolve().parents[2] / 'data' / 'khipu.db')
con = sqlite3.connect(db)
q = lambda s: pd.read_sql(s, con)
cord = q('select KHIPU_ID k, CORD_ID c, CORD_CLASSIFICATION cl, CLUSTER_ID g, TERMINATION term, CORD_ORDINAL o from cord where CORD_LEVEL=1')
cord = cord[~cord.cl.fillna('').isin(['T', 'K', 'M']) & cord.g.notna()].sort_values(['k', 'o', 'c'])
col = q('select CORD_ID c, FULL_COLOR f, COLOR_CD_1 d, COLOR_RANGE r, color_id i from ascher_cord_color where PCORD_FLAG=0')
col = col.sort_values(['c', 'r', 'i'], kind='stable').groupby('c', sort=False).head(1)
colour = {r.c: re.sub(r'\([^)]*\)', '', (r.f if isinstance(r.f, str) and r.f else r.d if isinstance(r.d, str) else '')).strip()
          for r in col.itertuples()}
kn = q('select CORD_ID c, knot_value_type v from knot').fillna(0)
amt = kn.groupby('c').v.sum().to_dict()
if 'fake' in sys.argv:
    amt = shuffled(db)
main = q('select KHIPU_ID k, PROVENANCE p, MUSEUM_NAME m, INVESTIGATOR_NUM n from khipu_main').set_index('k')

def family(k):
    p = re.sub(r'[?"]', '', main.p[k] or '').strip().lower()
    if p not in ('', 'unknown'):
        return p
    m = (main.m[k] or '').replace('"', '').strip().lower()
    return 'museum: ' + m if m not in ('', 'unknown') else 'khipu %d' % k

# khipu -> groups -> list of cords [colour, broken, id]
K = {}
for r in cord.itertuples():
    K.setdefault(r.k, {}).setdefault(r.g, []).append([colour.get(r.c, ''), r.term == 'B', r.c])
K = {k: list(v.values()) for k, v in sorted(K.items())}

def template(groups, least):
    count = {}
    for g in groups:
        s = tuple(x[0] for x in g)
        if len(s) >= 3 and len(set(s)) == len(s) and '' not in s:
            count[s] = count.get(s, 0) + 1
    ok = [(n * len(s), s) for s, n in count.items() if n >= least]
    return max(ok)[1] if ok else None

def build(least=3, kinds=None, broken_ok=False, drop=None, head=False, plain=False):
    out = []
    for k, groups in K.items():
        T = template(groups, least)
        if T is None:
            continue
        if plain and not all(x.isalnum() for x in T):
            continue
        gone = drop(k, groups) if drop else set()
        bad = lambda x: (x[1] and not broken_ok) or x[2] in gone
        reg, irr = [], []
        for g in groups:
            s = tuple(x[0] for x in g)
            if s == T:
                row = [None if bad(x) else x[2] for x in g]
                if head:
                    row[0] = None
                reg.append(row)
                continue
            shared = [x for x in s if x in T]
            if len(set(shared)) != len(shared) or len(shared) < 2:
                continue
            order = [T.index(x) for x in shared]
            if order != sorted(order):
                kind = 'swap'
            elif len(shared) == len(s):
                kind = 'skip'
            elif len(shared) == len(T):
                kind = 'add'
            else:
                kind = 'skip+add'
            if kinds and kind not in kinds:
                continue
            cells = [(j, T.index(x[0]), x[2]) for j, x in enumerate(g) if x[0] in T and j < len(T) and not bad(x)]
            if head:
                cells = [t for t in cells if t[0] and t[1]]
            if len(cells) >= 2 and any(j != i for j, i, _ in cells):
                irr.append(cells)
        if irr and reg:
            out.append(dict(k=k, fam=family(k), rec=re.match('[A-Za-z]*', main.n[k] or '').group().upper(),
                            K=len(T), reg=reg, irr=irr))
    return out

def val(c):
    return np.log10(1 + amt.get(c, 0))

def column(M, K):
    M = M[(~np.isnan(M)).sum(1) >= 2] if len(M) else M
    if not len(M):
        return np.zeros(K), 0.0
    D = M - np.nanmean(M, 1, keepdims=True)
    have = ~np.isnan(D)
    mu = np.where(have.any(0), np.nansum(D, 0) / np.maximum(have.sum(0), 1), 0.0)
    s2 = np.nansum((D - mu) ** 2) / max(1, (len(M) - 1) * (K - 1))
    return mu, s2

def block(y, mu, s2, cells):
    X = np.array([[mu[i], mu[j]] for j, i, _ in cells])
    y = np.asarray(y)
    return y - y.mean(), X - X.mean(0), 1 / max(s2, 0.04)

def fit(blocks):
    y = np.concatenate([b[0] for b in blocks])
    X = np.vstack([b[1] for b in blocks])
    w = np.concatenate([np.full(len(b[0]), b[2]) for b in blocks])
    sw = np.sqrt(w)
    return np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)[0], y, X, w

def signs(y, X, w, fam, which):
    z, o = X[:, which], X[:, 1 - which]
    b0 = (w * o * y).sum() / (w * o * o).sum()
    zr = z - o * (w * o * z).sum() / (w * o * o).sum()
    sc = pd.Series(w * zr * (y - b0 * o)).groupby(fam).sum().to_numpy()
    n = len(sc)
    if n <= 16:
        S = np.array(list(itertools.product((1, -1), repeat=n)))
    else:
        r = random.Random(7)
        S = np.array([[r.choice((1, -1)) for _ in range(n)] for _ in range(20000)])
    return float(np.mean(S @ sc >= sc.sum() - 1e-12))

def analyse(S, draws=4999, label='', quiet=False):
    if not S:
        print(label, ': no sample'); return None
    blocks, fam, pre = [], [], []
    for x in S:
        M = np.array([[np.nan if c is None else val(c) for c in r] for r in x['reg']], float)
        mu, s2 = column(M, x['K'])
        for cells in x['irr']:
            blocks.append(block([val(c) for _, _, c in cells], mu, s2, cells))
            fam += [x['fam']] * len(cells)
        if draws:
            pre.append((x, M, [column(np.delete(M, h, 0), x['K']) for h in range(len(M))]))
    (a, b), y, X, w = fit(blocks)
    fam = np.array(fam)
    r = dict(a=a, b=b, pa=signs(y, X, w, fam, 0), pb=signs(y, X, w, fam, 1), khipus=len(S), fams=len(set(fam)),
             groups=len(blocks), cells=len(y))
    if draws:
        rng = random.Random(2)
        vals = []
        for _ in range(draws):
            bl = []
            for x, M, loo in pre:
                for cells in x['irr']:
                    h = rng.randrange(len(M))
                    cc = [t for t in cells if not np.isnan(M[h, t[0]])]
                    if len(cc) >= 2:
                        bl.append(block([M[h, j] for j, _, _ in cc], *loo[h], cc))
            vals.append(fit(bl)[0][0])
        r['ppl'] = (1 + sum(v >= a for v in vals)) / (1 + draws)
        r['plmean'] = float(np.mean(vals))
    if not quiet:
        extra = '  placebo p %.4f (mean a %.3f)' % (r['ppl'], r['plmean']) if draws else ''
        print('%s: khipus %d families %d irregular groups %d cells %d  a(colour) %.3f  b(place) %.3f  family-sign p %.4f (for b %.4f)%s'
              % (label, r['khipus'], r['fams'], r['groups'], r['cells'], a, b, r['pa'], r['pb'], extra))
    return r

def zeros(k, gs):
    return {x[2] for g in gs for x in g if amt.get(x[2], 0) == 0}

def subtotals(k, gs):
    out = set()
    for g in gs:
        vs = [amt.get(x[2], 0) for x in g]
        if len(g) >= 3:
            out |= {x[2] for x, v in zip(g, vs) if v > 0 and v == sum(vs) - v}
    return out

def copies(k, gs):
    T = template(gs, 3)
    seen, out = set(), set()
    for g in gs:
        key = (tuple(x[0] for x in g) == T, tuple((x[0], amt.get(x[2], 0)) for x in g))
        if key in seen:
            out |= {x[2] for x in g}
        seen.add(key)
    return out

print('FAKE (shuffled amounts)' if 'fake' in sys.argv else 'REAL')
S = build()
r = analyse(S, label='MAIN')
print('VERDICT:', 'colour' if r['pa'] < .05 and r['ppl'] < .05 and r['a'] > r['b'] else
      'place' if r['pb'] < .05 and r['a'] < r['b'] / 2 else 'cannot tell')
analyse(build(kinds=('skip', 'skip+add', 'add')), label='1 left-out and added only')
analyse(build(least=2), label='2 two exact groups')
analyse(build(broken_ok=True), label='3 broken used')
analyse(build(drop=zeros), label='4 no zero amounts')
analyse(build(head=True), label='5 first place left out')
analyse(build(drop=subtotals), label='6 subtotals left out')
D = build(drop=copies)
for x in D:
    x['reg'] = [row for row in x['reg'] if any(c is not None for c in row)]
analyse(D, label='7 copied groups once')
analyse(build(plain=True), label='8 plain colours only')
for label, key in (('9 without family', 'fam'), ('9 without recorder', 'rec')):
    res = [(v, analyse([x for x in S if x[key] != v], 0, quiet=True)) for v in sorted({x[key] for x in S})]
    print('%s: a from %.3f to %.3f, family-sign p from %.4f to %.4f; lowest a without %s'
          % (label, min(t['a'] for _, t in res), max(t['a'] for _, t in res), min(t['pa'] for _, t in res),
             max(t['pa'] for _, t in res), min(res, key=lambda t: t[1]['a'])[0]))
for kind in ('swap', 'skip', 'add', 'skip+add'):
    analyse(build(kinds=(kind,)), 0, '10 only ' + kind)
