"""Added after the real run (not in RULES.md): other meanings of "place". When a colour is left out or added, cords could
be lined up from the last cord, or stretched over the group, instead of counted from the first."""
import math, itertools, collections
import numpy as np
from common import *

khipus, main, amount = load()
y = lambda c: math.log10(1 + amount[c])
size = {c[2]: len(g) for gs in khipus.values() for g in gs for c in g}

def places(j, n, K):
    first = j
    last = j + K - n
    stretched = round(j * (K - 1) / (n - 1)) if n > 1 else 0
    return {'first': first, 'last': min(max(last, 0), K - 1), 'stretched': min(max(stretched, 0), K - 1)}

def data(S, names):
    Y, X, W, F, Kh = [], [], [], [], []
    for x in S:
        rows = [[None if c is None else y(c) for c in r] for r in x['regular']]
        mu, s2 = columns(rows, len(x['T']))
        for g in x['irregular']:
            P = [places(j, size[c], len(x['T'])) for j, _, c in g['cells']]
            v = np.array([y(c) for _, _, c in g['cells']])
            M = np.array([[mu[i]] + [mu[p[m]] for m in names] for (_, i, _), p in zip(g['cells'], P)])
            Y += list(v - v.mean()); X += list(M - M.mean(0))
            W += [1 / max(s2, FLOOR)] * len(v); F += [x['fam']] * len(v); Kh += [x['k']] * len(v)
    return np.array(Y), np.array(X), np.array(W), np.array(F), np.array(Kh)

def colour_test(Y, X, W, F):
    """Slopes, and the family-sign p of RULES.md for colour with any number of place columns."""
    sw = np.sqrt(W)
    coef = np.linalg.lstsq(X * sw[:, None], Y * sw, rcond=None)[0]
    O = X[:, 1:] * sw[:, None]
    res = lambda v: v * sw - O @ np.linalg.lstsq(O, v * sw, rcond=None)[0]
    score = res(X[:, 0]) * res(Y)
    s = np.array([score[F == f].sum() for f in sorted(set(F))])
    signs = np.array(list(itertools.product((1, -1), repeat=len(s))))
    return coef, float(np.mean(signs @ s >= s.sum() - 1e-12))

for label, S in (('all irregular', sample(khipus, main)),
                 ('left-out and added only', sample(khipus, main, kinds=('skip', 'skip+add', 'add'))),
                 ('exchanged only', sample(khipus, main, kinds=('swap',)))):
    print(label)
    for names in (['first'], ['last'], ['stretched'], ['first', 'last']):
        Y, X, W, F, _ = data(S, names)
        coef, p = colour_test(Y, X, W, F)
        print('  colour %.2f, place %s; family-sign p for colour %.4f'
              % (coef[0], ', '.join('%s %.2f' % t for t in zip(names, coef[1:])), p))

S = sample(khipus, main)
Y, X, W, F, Kh = data(S, ['first'])
loo = [(colour_test(Y[Kh != k], X[Kh != k], W[Kh != k], F[Kh != k]), k) for k in sorted(set(Kh))]
print('leave one khipu out: colour %.2f to %.2f, p up to %.4f (without %s)'
      % (min(c[0] for (c, p), k in loo), max(c[0] for (c, p), k in loo), max(p for (c, p), k in loo),
         main[max(loo, key=lambda t: t[0][1])[1]]['INVESTIGATOR_NUM']))
for f in sorted(set(F)):
    m = F == f
    c = np.linalg.lstsq(X[m] * np.sqrt(W[m])[:, None], Y[m] * np.sqrt(W[m]), rcond=None)[0]
    print('  family %-45s khipus %d cells %3d  colour %6.2f place %6.2f' % (f[:45], len(set(Kh[m])), m.sum(), *c))
# which khipus weigh most in the fit
info = {k: float((W[Kh == k][:, None] * (X[Kh == k, :1] - X[Kh == k, 1:]) ** 2).sum()) for k in set(Kh)}
tot = sum(info.values())
for k, v in sorted(info.items(), key=lambda t: -t[1])[:6]:
    c, _ = colour_test(Y[Kh != k], X[Kh != k], W[Kh != k], F[Kh != k])
    print('  share of information %.2f %s %s; without it colour %.2f place %.2f' % (v / tot, main[k]['INVESTIGATOR_NUM'], family(k, main), *c))

# the khipu that weighs most: everything without it, and what it looks like
k0 = max(info, key=info.get)
rest = [x for x in S if x['k'] != k0]
pts = points(rest, y)
a, b = slopes(pts)
print('without %s: colour %.3f place %.3f, family-sign p %.4f, placebo p %.4f'
      % (main[k0]['INVESTIGATOR_NUM'], a, b, sign_p(pts), placebo(rest, y, a, 4999, 1)[1]))
x = [x for x in S if x['k'] == k0][0]
print(main[k0]['INVESTIGATOR_NUM'], 'template', x['T'])
for g in khipus[k0]:
    print('   ', ' '.join('%s=%d%s' % (c[0], amount[c[2]], '*' if c[1] else '') for c in g))
