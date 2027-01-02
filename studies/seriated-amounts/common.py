"""Sample and statistics for the controls (see RULES.md)."""
import math, re, random, statistics
from clindaniel import load, classify, DB

def family(k, main):
    m = main.get(k, {})
    p = re.sub(r'[?"]', '', m.get('PROVENANCE') or '').strip().lower()
    if p not in ('', 'unknown'):
        return p
    mu = (m.get('MUSEUM_NAME') or '').replace('"', '').strip().lower()
    return 'museum: ' + mu if mu not in ('', 'unknown') else 'khipu %d' % k

def equal_draw(values, K=5):
    """Expected log10 of the largest of K non-zero amounts drawn without replacement (exact, no random numbers)."""
    v = sorted(a for a in values if a > 0)
    n = len(v)
    if n < K:
        return None
    return sum(math.comb(i, K - 1) * math.log10(v[i]) for i in range(K - 1, n)) / math.comb(n, K)

def sample(db=None, K=5):
    import clindaniel
    if db: clindaniel.DB = db
    kh, main = clindaniel.load()
    rows = []
    for k, cords in sorted(kh.items()):
        c = classify(cords)
        vals = [a for _, a in cords]
        z = equal_draw(vals, K)
        if c in ('banded', 'seriated') and z is not None:
            nz = [a for a in vals if a > 0]
            rows.append(dict(k=k, s=int(c == 'seriated'), z=z, ln=math.log10(len(cords)), n=len(cords),
                             mx=math.log10(max(nz)), med=math.log10(statistics.median(nz)), fam=family(k, main)))
    return rows, kh, main

def inv(A):
    p = len(A)
    M = [list(A[i]) + [float(i == j) for j in range(p)] for i in range(p)]
    for i in range(p):
        r = max(range(i, p), key=lambda q: abs(M[q][i])); M[i], M[r] = M[r], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for q in range(p):
            if q != i:
                M[q] = [a - M[q][i] * b for a, b in zip(M[q], M[i])]
    return [r[p:] for r in M]

def t_p(t, df):
    """Two-sided p of Student's t, by numerical integration."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    a, h = abs(t), abs(t) / 400
    area = sum((1 if i in (0, 400) else 4 if i % 2 else 2) * c * (1 + (i * h) ** 2 / df) ** (-(df + 1) / 2)
               for i in range(401)) * h / 3
    return max(0.0, 1 - 2 * area)

def t_crit(df, p=0.05):
    lo, hi = 0.0, 50.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_p(mid, df) > p else (lo, mid)
    return lo

def ols(X, y, groups, w=None):
    """Least squares with standard errors clustered by group (CR1). Returns coefficients, errors, groups."""
    N, p = len(y), len(X[0])
    w = w or [1.0] * N
    bread = inv([[sum(wi * x[i] * x[j] for x, wi in zip(X, w)) for j in range(p)] for i in range(p)])
    xy = [sum(wi * x[i] * t for x, t, wi in zip(X, y, w)) for i in range(p)]
    b = [sum(bread[i][j] * xy[j] for j in range(p)) for i in range(p)]
    score = {}
    for x, t, g, wi in zip(X, y, groups, w):
        e = t - sum(i * j for i, j in zip(b, x))
        s = score.setdefault(g, [0.0] * p)
        for i in range(p):
            s[i] += wi * x[i] * e
    G = len(score)
    meat = [[sum(s[i] * s[j] for s in score.values()) for j in range(p)] for i in range(p)]
    c = G / (G - 1) * (N - 1) / (N - p)
    V = [[c * sum(bread[i][a] * meat[a][d] * bread[d][j] for a in range(p) for d in range(p))
          for j in range(p)] for i in range(p)]
    return b, [math.sqrt(max(0, V[i][i])) for i in range(p)], G

def main_fit(rows, y='z', length=True, w=None):
    X = [[1.0, r['s']] + ([r['ln']] if length else []) for r in rows]
    b, se, G = ols(X, [r[y] for r in rows], [r['fam'] for r in rows], w)
    return dict(b=b[1], se=se[1], G=G, p=t_p(b[1] / se[1], G - 1), hi=b[1] + t_crit(G - 1) * se[1],
                lo=b[1] - t_crit(G - 1) * se[1])

def effect_size(kh):
    """The thesis's effect as a standardised difference: its own measure, its own sample."""
    g = {0: [], 1: []}
    for cords in kh.values():
        c = classify(cords)
        m = max(a for _, a in cords)
        if c in ('banded', 'seriated') and m > 0:
            g[int(c == 'seriated')].append(math.log10(m))
    sd = math.sqrt(sum(statistics.variance(v) * (len(v) - 1) for v in g.values()) / (len(g[0]) + len(g[1]) - 2))
    return (statistics.mean(g[1]) - statistics.mean(g[0])) / sd
