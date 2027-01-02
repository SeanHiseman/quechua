"""Power of the main test. Uses classes, lengths and families; amounts only pooled over both classes
(for the noise), except the thesis's own comparison, which sets the effect size."""
import random, math, statistics, collections
from common import *

rows, kh, main = sample()
d = effect_size(kh)
# noise, from all sampled khipus together: slope on length, then family and khipu parts of what is left
X = [[1.0, r['ln']] for r in rows]
b, _, G = ols(X, [r['z'] for r in rows], [r['fam'] for r in rows])
res = [r['z'] - b[0] - b[1] * r['ln'] for r in rows]
fam = collections.defaultdict(list)
for r, e in zip(rows, res): fam[r['fam']].append(e)
N = len(rows); m = statistics.mean(res)
msb = sum(len(v) * (statistics.mean(v) - m) ** 2 for v in fam.values()) / (G - 1)
msw = sum(sum((x - statistics.mean(v)) ** 2 for x in v) for v in fam.values()) / (N - G)
n0 = (N - sum(len(v) ** 2 for v in fam.values()) / N) / (G - 1)
vf = max(0, (msb - msw) / n0); vw = msw
sd = math.sqrt(vf + vw)
print('sample %d khipus (%d banded, %d seriated), %d families' % (N, sum(not r['s'] for r in rows), sum(r['s'] for r in rows), G))
print("thesis effect: standardised difference %.3f; family share of noise %.2f; sd %.3f" % (d, vf / (vf + vw), sd))
random.seed(20270102)
for label, frac in (('thesis effect', 1), ('half', 0.5), ('none (false positives)', 0)):
    hit = excl = 0; R = 1000
    for _ in range(R):
        u = {f: random.gauss(0, math.sqrt(vf)) for f in fam}
        sim = [dict(r, z=b[0] + b[1] * r['ln'] + frac * d * sd * r['s'] + u[r['fam']] + random.gauss(0, math.sqrt(vw))) for r in rows]
        f = main_fit(sim)
        hit += f['b'] > 0 and f['p'] < 0.05
        excl += f['hi'] < d * sd / 2
    print('%-24s passes %.2f   upper bound below half the thesis effect %.2f' % (label, hit / R, excl / R))
