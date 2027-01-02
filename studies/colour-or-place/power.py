"""Power, before the real test. Amounts are read only from the regular groups (the plain column pattern, which does
not separate colour from place). Amounts of the irregular groups are simulated."""
import math, random, statistics, collections
from common import *

khipus, main, amount = load()
y = lambda c: math.log10(1 + amount[c])

def model(S):
    for x in S:
        rows = [[None if c is None else y(c) for c in r] for r in x['regular']]
        K, n = len(x['T']), len(rows)
        mu, s2 = columns(rows, K)
        vb = sum(v * v for v in mu) / (K - 1)
        shrink = max(0, 1 - (s2 / n) / vb) if vb > 0 else 0
        x['true'] = [v * shrink for v in mu]
        x['s2'], x['share'] = s2, max(0, vb - s2 / n) / max(1e-12, max(0, vb - s2 / n) + s2)
        res = []
        for r in rows:
            have = [(a, v) for a, v in enumerate(r) if v is not None]
            if len(have) >= 2:
                m = statistics.mean(v for _, v in have)
                res += [(v - m - mu[a]) * math.sqrt(n * K / max(1, (n - 1) * (K - 1))) for a, v in have]
        x['res'] = res

def run(label, S, reps=500):
    model(S)
    fams = {x['fam'] for x in S}
    cells = sum(j != i for x in S for g in x['irregular'] for j, i, _ in g['cells'])
    print('%s: khipus %d, families %d, irregular groups %d, cords off their place %d; column share of within-group variance: median %.2f'
          % (label, len(S), len(fams), sum(len(x['irregular']) for x in S), cells, statistics.median(x['share'] for x in S)))
    rng = random.Random(1)
    for truth, strength in (('colour', 1), ('colour', .5), ('place', 1), ('neither', 0)):
        sp = pp = both = 0
        for r in range(reps):
            fake = {}
            for x in S:
                m, res, K = x['true'], x['res'], len(x['T'])
                for g in x['regular']:
                    for a, c in enumerate(g):
                        if c is not None:
                            fake[c] = m[a] + rng.choice(res)
                for g in x['irregular']:
                    for j, i, c in g['cells']:
                        fake[c] = (strength * m[i if truth == 'colour' else j] if truth != 'neither' else 0) + rng.choice(res)
            pts = points(S, fake.__getitem__)
            a, b = slopes(pts)
            s = sign_p(pts) < .05
            p = placebo(S, fake.__getitem__, a, 99, r)[1] < .05 if r < 200 else False
            sp += s
            if r < 200:
                pp += p; both += s and p and a > b
        print('  truth %-7s strength %.1f: family signs pass %.0f%%, placebo pass %.0f%%, verdict "colour" %.0f%%'
              % (truth, strength, 100 * sp / reps, pp / 2, both / 2))

if __name__ == '__main__':
    run('main sample', sample(khipus, main))
    run('skips and additions only', sample(khipus, main, kinds=('skip', 'skip+add', 'add')))
    run('two exact groups enough', sample(khipus, main, minimum=2))
