"""Python 3 port of the class rules in Clindaniel 2019, appendices A.3 and A.4, run on OKR 2.1.0 (data/khipu.db).
Also the loader used by the controls."""
import sqlite3, re, math, collections, sys, os
DB = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'khipu.db')
BREZINE = {'W': 'A1', 'PK': 'R2', 'RM': 'R3', 'SR': 'R3', 'VR': 'R4', 'SB': 'N3', 'R0': 'N3', '0R': 'N3', 'R': 'N4', 'YY': 'Y2', 'SY': 'Y3', '0Y': 'Y3', 'PG': 'G2', 'GG': 'G3', 'DG': 'G4', '0D': 'G4', 'VG': 'G4', 'YG': 'G4', 'GR': 'G4', 'BL': 'H2', 'BG': 'H3', 'PB': 'H3', 'GL': 'H3', 'TG': 'H4', 'VB': 'H4', 'LC': 'H4', 'YB': 'B2', 'BY': 'B2', 'AB': 'B2', 'RL': 'B2', 'GB': 'B2', 'FR': 'B3', '0B': 'B3', 'MB': 'B3', 'LB': 'B3', 'BS': 'B3', 'B': 'B3', 'RB': 'B3', 'NB': 'B3', 'EB': 'B3', 'CB': 'B4', 'BD': 'B4', 'HB': 'B4', 'BB': 'B4', 'KB': 'B4', 'RD': 'B4', 'PR': 'B4', 'DB': 'B4', '0G': 'L2', 'G': 'L3', 'G0': 'L3', '0L': 'L4', 'D0': 'L4', 'LG': 'M2', 'RG': 'M3', 'MG': 'M3', 'LA': 'M3', 'GY': 'M4', 'LD': 'M4', 'GA': 'M4', 'KG': 'M4', 'FB': 'Z5', '0K': 'Z5', 'LK': 'Z5'}

def load(classified_out=('T', 'K', 'M')):
    """khipu id -> list of (colour string as recorded, value) for pendant cords in cord order; and khipu_main rows."""
    c = sqlite3.connect(DB)
    val = collections.Counter()
    for cid, v in c.execute('select CORD_ID, knot_value_type from knot'):
        val[cid] += v or 0
    col = {}
    for cid, full, code in c.execute('select CORD_ID, FULL_COLOR, COLOR_CD_1 from ascher_cord_color '
                                     'where PCORD_FLAG=0 order by COLOR_RANGE desc, color_id desc'):
        col[cid] = full or code or ''
    kh = collections.defaultdict(list)
    for k, cid, cl in c.execute('select KHIPU_ID, CORD_ID, CORD_CLASSIFICATION from cord where CORD_LEVEL=1 '
                                'order by KHIPU_ID, CORD_ORDINAL, CORD_ID'):
        if (cl or '') not in classified_out:
            kh[k].append((col.get(cid, ''), int(val[cid])))
    c.row_factory = sqlite3.Row
    main = {r['KHIPU_ID']: dict(r) for r in c.execute('select * from khipu_main')}
    return kh, main

def brezine(s):
    return ','.join(BREZINE[x] for x in re.split('[^a-zA-Z0]', s) if x in BREZINE)

def matches(pattern, colours):
    """findColorPattern: exact positional matches of the two-cord pattern; neighbouring hits count once."""
    n = len(colours)
    r = [0.0] + [sum(a == b for a, b in zip(pattern, colours[i:i+2])) / 2 if len(colours[i:i+2]) == 2 else 0.0
                 for i in range(n + 3)]
    return sum(1 for t in range(1, len(r) - 1) if r[t] > 0.9 and r[t] > r[t-1] and r[t] >= r[t+1])

def seriated(colours, required=4):
    seen = set()
    for j in range(len(colours) - 2):
        p = tuple(colours[j:j+2])
        if p not in seen:
            seen.add(p)
            if matches(p, colours) > required:
                return True
    return False

def banded(colours, share=0.5):
    """isColorBanded as printed: it stores run n at index n of an array and then keeps indices 0..runs-1,
    so the last run is never counted (and a one-colour khipu is not banded)."""
    runs = []
    prev = None
    for x in colours:
        if runs and x == prev: runs[-1] += 1
        else: runs.append(1)
        prev = x
    return sum(r for r in runs[:-1] if r > 2) / len(colours) > share

def classify(cords):
    c = [brezine(x) for x, _ in cords]
    b, s = banded(c), seriated(c)
    return 'both' if b and s else 'banded' if b else 'seriated' if s else 'neither'

def logit(X, y, iters=40):
    """Maximum-likelihood logistic regression by Newton steps. Returns (coefficients, standard errors) or None."""
    p = len(X[0]); b = [0.0] * p
    for _ in range(iters):
        g = [0.0] * p; H = [[0.0] * p for _ in range(p)]
        for x, t in zip(X, y):
            q = 1 / (1 + math.exp(-max(-30, min(30, sum(i * j for i, j in zip(b, x))))))
            w = q * (1 - q)
            for i in range(p):
                g[i] += (t - q) * x[i]
                for j in range(p): H[i][j] += w * x[i] * x[j]
        A = [H[i] + [1.0 if j == i else 0.0 for j in range(p)] for i in range(p)]
        for i in range(p):
            if abs(A[i][i]) < 1e-9: return None
            A[i] = [v / A[i][i] for v in A[i]]
            for k in range(p):
                if k != i: A[k] = [a - A[k][i] * b_ for a, b_ in zip(A[k], A[i])]
        inv = [r[p:] for r in A]
        step = [sum(inv[i][j] * g[j] for j in range(p)) for i in range(p)]
        b = [i + j for i, j in zip(b, step)]
        if max(map(abs, b)) > 30: return None
        if max(map(abs, step)) < 1e-8: break
    return b, [math.sqrt(inv[i][i]) for i in range(p)]

def reproduce():
    kh, main = load()
    cls = {k: classify(v) for k, v in kh.items()}
    print('khipus with pendants', len(kh), dict(collections.Counter(cls.values())))
    X, y, zero = [], [], 0
    for k, v in kh.items():
        if cls[k] in ('banded', 'seriated'):
            m = max(a for _, a in v)
            if m == 0: zero += 1; continue
            X.append([1.0, math.log10(m)]); y.append(cls[k] == 'seriated')
    b, se = logit(X, y)
    print('largest value zero (left out)', zero, '| in the regression', len(y))
    print('ln odds seriated = %.3f + %.3f * log10(largest pendant value); se %.3f, z %.2f' % (b[0], b[1], se[1], b[1] / se[1]))
    print('Thesis: banded 101, seriated 168, 262 in the regression, -1.209 + 0.786, se 0.164, z 4.79')

if __name__ == '__main__':
    reproduce()
