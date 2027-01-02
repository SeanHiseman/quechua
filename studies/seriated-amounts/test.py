"""Main test and side checks, program 1 (see RULES.md). Usage: python test.py [database] [rows.json]"""
import sys, json, math, random, statistics, collections, sqlite3
import clindaniel
from clindaniel import classify, brezine, seriated, logit
from common import *

def show(name, f):
    print('%-34s b %+.4f se %.4f families %d p %.4g interval %+.4f %+.4f' % (name, f['b'], f['se'], f['G'], f['p'], f['lo'], f['hi']))

def fit(X, y, fam, col=1, w=None):
    b, se, G = ols(X, y, fam, w)
    t = t_crit(G - 1)
    return dict(b=b[col], se=se[col], G=G, p=t_p(b[col] / se[col], G - 1), lo=b[col] - t * se[col], hi=b[col] + t * se[col])

def run(db=None, dump=None):
    rows, kh, main = sample(db)
    print('sample %d: banded %d, seriated %d, families %d' % (len(rows), sum(not r['s'] for r in rows), sum(r['s'] for r in rows), len({r['fam'] for r in rows})))
    if dump:
        json.dump({str(r['k']): [r['s'], round(r['z'], 9), r['n'], r['fam']] for r in rows}, open(dump, 'w'))
    f = main_fit(rows); show('MAIN', f)
    u = main_fit(rows, 'mx', length=False); show('thesis measure, no length term', u)
    print('VERDICT:', 'THE CLAIM STANDS' if f['b'] > 0 and f['p'] < 0.05 else
          'EXPLAINED BY LENGTH' if f['hi'] < 0.256 and u['b'] > 0 and u['p'] < 0.05 else 'CANNOT TELL')
    show('1 median non-zero amount', main_fit(rows, 'med'))
    show('2 K=10', main_fit(sample(db, 10)[0]))
    c = sqlite3.connect(db or clindaniel.DB)
    broken = {r[0] for r in c.execute("select CORD_ID from cord where TERMINATION in ('B','R')")}
    ids = collections.defaultdict(list)
    for k, cid, cl in c.execute('select KHIPU_ID, CORD_ID, CORD_CLASSIFICATION from cord where CORD_LEVEL=1 order by KHIPU_ID, CORD_ORDINAL, CORD_ID'):
        if (cl or '') not in ('T', 'K', 'M'):
            ids[k].append(cid)
    rb = []
    for k, cords in sorted(kh.items()):
        cl = classify(cords)
        z = equal_draw([0 if cid in broken else a for cid, (_, a) in zip(ids[k], cords)])
        if cl in ('banded', 'seriated') and z is not None:
            rb.append(dict(s=int(cl == 'seriated'), z=z, ln=math.log10(len(cords)), fam=family(k, main)))
    show('3 broken cords as zero', main_fit(rb))
    show('4 thesis measure with length', main_fit(rows, 'mx'))
    q = statistics.quantiles([r['n'] for r in rows], n=4)
    band = [sum(r['n'] > x for x in q) for r in rows]
    y = [r['z'] for r in rows]; fam = [r['fam'] for r in rows]
    show('5 quarters of length', fit([[1, r['s']] + [int(b == i) for i in (1, 2, 3)] for r, b in zip(rows, band)], y, fam))
    for i in range(4):
        g = [[r['z'] for r, b in zip(rows, band) if b == i and r['s'] == s] for s in (0, 1)]
        print('   quarter %d: banded n=%d, seriated n=%d, difference %+.4f' % (i + 1, len(g[0]), len(g[1]), statistics.mean(g[1]) - statistics.mean(g[0])))
    size = collections.Counter(fam)
    show('6 families weighted equally', main_fit(rows, w=[1 / size[r['fam']] for r in rows]))
    by = collections.defaultdict(list)
    for r in rows:
        by[r['fam']].append(r)
    X, y2, g2, signs = [], [], [], []
    for name, v in sorted(by.items()):
        ss = [r['s'] for r in v]
        if 0 < sum(ss) < len(ss):
            ms, mz, ml = (statistics.mean(r[x] for r in v) for x in ('s', 'z', 'ln'))
            for r in v:
                X.append([r['s'] - ms, r['ln'] - ml]); y2.append(r['z'] - mz); g2.append(name)
        if sum(ss) >= 3 and len(ss) - sum(ss) >= 3:
            signs.append((name, len(ss) - sum(ss), sum(ss), statistics.mean(r['z'] for r in v if r['s']) - statistics.mean(r['z'] for r in v if not r['s'])))
    show('7 within family', fit(X, y2, g2, col=0))
    for row in signs:
        print('   %s: banded %d, seriated %d, difference %+.4f' % row)
    allk = [(k, v) for k, v in sorted(kh.items()) if any(a > 0 for _, a in v)]
    mx = [[1.0, math.log10(max(a for _, a in v))] for _, v in allk]
    z = [equal_draw([a for _, a in v]) for _, v in allk]
    cols = [[brezine(x) for x, _ in v] for _, v in allk]
    def measures(lab):
        g = [[a for a, l in zip(z, lab) if a is not None and l == s] for s in (0, 1)]
        return logit(mx, lab)[0][1], statistics.fmean(g[1]) - statistics.fmean(g[0]), sum(lab)
    real = measures([int(seriated(c)) for c in cols])
    random.seed(20270102)
    fake = []
    for _ in range(200):
        lab = []
        for c in cols:
            c2 = c[:]; random.shuffle(c2); lab.append(int(seriated(c2)))
        fake.append(measures(lab))
    for i, name in ((2, 'khipus labelled 1'), (0, 'slope of label on log10 largest'), (1, 'difference in mean z')):
        v = sorted(x[i] for x in fake)
        print('8 %-32s real %.4f | shuffled median %.4f, 95%% range %.4f to %.4f' % (name, real[i], statistics.median(v), v[4], v[-5]))

if __name__ == '__main__':
    run(*sys.argv[1:])
