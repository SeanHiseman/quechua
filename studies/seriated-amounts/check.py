"""Second program, written from the text of RULES.md; imports nothing from the first. Needs numpy and scipy.
Usage: python check.py [database] [rows.json]"""
import sys, os, re, json, math, sqlite3, itertools, collections
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'data', 'khipu.db')
rules = open(os.path.join(HERE, 'RULES.md'), encoding='utf-8').read()
table = rules.split('group: codes.')[1].split('## Classes')[0]
GROUP = {code: g for g, codes in re.findall(r'([A-Z]\d): ([A-Z0-9 ]+?)[;.]', table) for code in codes.split()}
assert len(GROUP) == 64

db = sqlite3.connect(DB)
amount = dict(db.execute('select CORD_ID, sum(knot_value_type) from knot group by CORD_ID'))
colour = {}
for cid, _, _, full, first in sorted(db.execute('select CORD_ID, COLOR_RANGE, color_id, FULL_COLOR, COLOR_CD_1 from ascher_cord_color where PCORD_FLAG=0'),
                                     key=lambda r: (r[0] or 0, r[1] or 0, r[2] or 0)):
    colour.setdefault(cid, full or first or '')
broken = {r[0] for r in db.execute("select CORD_ID from cord where TERMINATION='B' or TERMINATION='R'")}
khipus = collections.defaultdict(list)
for k, cid, cl, _ in db.execute('select KHIPU_ID, CORD_ID, CORD_CLASSIFICATION, CORD_ORDINAL from cord where CORD_LEVEL=1 order by 1, 4, 2'):
    if cl not in ('T', 'K', 'M'):
        khipus[k].append(cid)
info = {k: (p, m) for k, p, m in db.execute('select KHIPU_ID, PROVENANCE, MUSEUM_NAME from khipu_main')}

def group_string(s):
    return ','.join(GROUP[t] for t in re.split('[^A-Za-z0]', s) if t in GROUP)

def passes_banding(seq):
    runs = [len(list(g)) for _, g in itertools.groupby(seq)]
    return sum(r for r in runs[:-1] if r >= 3) / len(seq) > 0.5

def passes_seriation(seq):
    n = len(seq)
    where = collections.defaultdict(list)
    for i in range(n - 1):
        where[(seq[i], seq[i + 1])].append(i)
    for i in range(n - 2):
        pos = where[(seq[i], seq[i + 1])]
        if len(pos) - sum(b - a == 1 for a, b in zip(pos, pos[1:])) > 4:
            return True
    return False

def kind(k):
    seq = [group_string(colour.get(c, '')) for c in khipus[k]]
    b, s = passes_banding(seq), passes_seriation(seq)
    return 'seriated' if s and not b else 'banded' if b and not s else 'other'
KIND = {k: kind(k) for k in khipus}

def family(k):
    for value, prefix in zip(info.get(k, (None, None)), ('', 'museum: ')):
        v = (value or '').lower().replace('?', '').replace('"', '').strip()
        if v not in ('', 'unknown'):
            return prefix + v
    return 'khipu %d' % k

def draw(values, K):
    v = sorted(x for x in values if x > 0)
    m = len(v)
    if m < K:
        return None
    return sum(math.comb(i, K - 1) / math.comb(m, K) * math.log10(v[i]) for i in range(K - 1, m))

def table_rows(K=5, zero_broken=False):
    out = []
    for k in sorted(khipus):
        if KIND[k] == 'other':
            continue
        vals = [0 if zero_broken and c in broken else (amount.get(c) or 0) for c in khipus[k]]
        z = draw(vals, K)
        if z is None:
            continue
        nz = [x for x in vals if x > 0]
        out.append(dict(k=k, s=1 if KIND[k] == 'seriated' else 0, z=z, n=len(vals), l=math.log10(len(vals)),
                        largest=math.log10(max(nz)), median=math.log10(float(np.median(nz))), fam=family(k)))
    return out

def regress(X, y, fam, col=1, w=None):
    X = np.array(X, float); y = np.array(y, float)
    w = np.ones(len(y)) if w is None else np.array(w, float)
    A = np.linalg.inv(X.T @ (X * w[:, None]))
    b = A @ (X.T @ (w * y))
    score = X * (w * (y - X @ b))[:, None]
    names = sorted(set(fam)); fam = np.array(fam, object)
    meat = sum(np.outer(v, v) for v in (score[fam == f].sum(0) for f in names))
    G, N, p = len(names), len(y), X.shape[1]
    V = A @ meat @ A * G / (G - 1) * (N - 1) / (N - p)
    se = math.sqrt(V[col, col]); t = stats.t.ppf(0.975, G - 1)
    return b[col], se, G, 2 * stats.t.sf(abs(b[col] / se), G - 1), b[col] - t * se, b[col] + t * se

def show(name, r):
    print('%-34s b %+.4f se %.4f families %d p %.4g interval %+.4f %+.4f' % ((name,) + r))

def model(rows, y='z', length=True, w=None):
    return regress([[1, r['s']] + ([r['l']] if length else []) for r in rows], [r[y] for r in rows], [r['fam'] for r in rows], w=w)

rows = table_rows()
print('sample %d: banded %d, seriated %d, families %d' % (len(rows), sum(1 - r['s'] for r in rows), sum(r['s'] for r in rows), len({r['fam'] for r in rows})))
if len(sys.argv) > 2:
    json.dump({str(r['k']): [r['s'], round(r['z'], 9), r['n'], r['fam']] for r in rows}, open(sys.argv[2], 'w'))
main = model(rows); show('MAIN', main)
plain = model(rows, 'largest', False); show('thesis measure, no length term', plain)
if main[0] > 0 and main[3] < 0.05:
    print('VERDICT: THE CLAIM STANDS')
elif main[5] < 0.256 and plain[0] > 0 and plain[3] < 0.05:
    print('VERDICT: EXPLAINED BY LENGTH')
else:
    print('VERDICT: CANNOT TELL')
show('1 median non-zero amount', model(rows, 'median'))
show('2 K=10', model(table_rows(10)))
show('3 broken cords as zero', model(table_rows(zero_broken=True)))
show('4 thesis measure with length', model(rows, 'largest'))
y = [r['z'] for r in rows]; fam = [r['fam'] for r in rows]
ns = sorted(r['n'] for r in rows)
cuts = []
for j in (1, 2, 3):  # the default of statistics.quantiles: position j(N+1)/4, interpolated
    h = j * (len(ns) + 1) / 4; i = int(h)
    cuts.append(ns[i - 1] + (h - i) * (ns[i] - ns[i - 1]))
q = np.searchsorted(cuts, [r['n'] for r in rows], side='left')
show('5 quarters of length', regress([[1, r['s'], b == 1, b == 2, b == 3] for r, b in zip(rows, q)], y, fam))
for i in range(4):
    g = [[r['z'] for r, b in zip(rows, q) if b == i and r['s'] == s] for s in (0, 1)]
    print('   quarter %d: banded n=%d, seriated n=%d, difference %+.4f' % (i + 1, len(g[0]), len(g[1]), np.mean(g[1]) - np.mean(g[0])))
count = collections.Counter(fam)
show('6 families weighted equally', model(rows, w=[1 / count[f] for f in fam]))
X, yy, gg, listed = [], [], [], []
for f in sorted(count):
    v = [r for r in rows if r['fam'] == f]
    s = np.array([r['s'] for r in v]); z = np.array([r['z'] for r in v]); l = np.array([r['l'] for r in v])
    if 0 < s.sum() < len(s):
        X += list(zip(s - s.mean(), l - l.mean())); yy += list(z - z.mean()); gg += [f] * len(v)
    if s.sum() >= 3 and (1 - s).sum() >= 3:
        listed.append((f, int((1 - s).sum()), int(s.sum()), z[s == 1].mean() - z[s == 0].mean()))
show('7 within family', regress(X, yy, gg, col=0))
for row in listed:
    print('   %s: banded %d, seriated %d, difference %+.4f' % row)

use = [k for k in sorted(khipus) if any((amount.get(c) or 0) > 0 for c in khipus[k])]
seqs = [[group_string(colour.get(c, '')) for c in khipus[k]] for k in use]
big = np.array([[1, math.log10(max(amount.get(c) or 0 for c in khipus[k]))] for k in use])
z = np.array([np.nan if (d := draw([amount.get(c) or 0 for c in khipus[k]], 5)) is None else d for k in use])
def measures(lab):
    lab = np.array(lab, float); b = np.zeros(2)
    for _ in range(30):
        p = 1 / (1 + np.exp(-big @ b))
        b += np.linalg.solve(big.T @ (big * (p * (1 - p))[:, None]), big.T @ (lab - p))
    ok = ~np.isnan(z)
    return b[1], z[ok & (lab == 1)].mean() - z[ok & (lab == 0)].mean(), lab.sum()
real = measures([passes_seriation(s) for s in seqs])
rng = np.random.default_rng(5)
fake = np.array([measures([passes_seriation([s[i] for i in rng.permutation(len(s))]) for s in seqs]) for _ in range(200)])
for i, name in ((2, 'khipus labelled 1'), (0, 'slope of label on log10 largest'), (1, 'difference in mean z')):
    v = np.sort(fake[:, i])
    print('8 %-32s real %.4f | shuffled median %.4f, 95%% range %.4f to %.4f' % (name, real[i], np.median(v), v[4], v[-5]))
