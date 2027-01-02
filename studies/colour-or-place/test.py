"""The test of RULES.md. `python test.py fake` runs it on shuffled amounts."""
import math, sys, collections, random
from common import *
from shuffle import shuffled

FAKE = 'fake' in sys.argv
khipus, main, amount = load()
if FAKE:
    amount = collections.Counter(shuffled(DB))
y = lambda c: math.log10(1 + amount[c])

def fit(S, draws=4999):
    pts = points(S, y)
    a, b = slopes(pts)
    out = dict(khipus=len(S), fams=len({x['fam'] for x in S}), groups=sum(len(x['irregular']) for x in S),
               cells=len(pts), a=a, b=b, pa=sign_p(pts), pb=sign_p(pts, 1))
    if draws:
        fake, p = placebo(S, y, a, draws, 1)
        out.update(ppl=p, plmean=sum(fake) / len(fake))
    return out

def show(label, S, draws=4999):
    if not S:
        print(label, ': no sample'); return None
    r = fit(S, draws)
    extra = '  placebo p %.4f (mean a %.3f)' % (r['ppl'], r['plmean']) if draws else ''
    print('%s: khipus %d families %d irregular groups %d cells %d  a(colour) %.3f  b(place) %.3f  family-sign p %.4f (for b %.4f)%s'
          % (label, r['khipus'], r['fams'], r['groups'], r['cells'], r['a'], r['b'], r['pa'], r['pb'], extra))
    return r

def informative(x):
    """Re-apply the condition for an informative group after dropping cords."""
    regular = x['regular']
    x['irregular'] = [g for g in x['irregular'] if len(g['cells']) >= 2 and any(i != j for j, i, _ in g['cells'])]
    return x if x['irregular'] and regular else None

def without(drop):
    """Main sample with the cords in `drop(khipu groups)` treated like broken ones."""
    new = {}
    for k, groups in khipus.items():
        d = drop(groups)
        new[k] = [[(c[0], c[1] or c[2] in d, c[2]) for c in g] for g in groups]
    return sample(new, main)

S = sample(khipus, main)
print('FAKE (shuffled amounts)' if FAKE else 'REAL')
r = show('MAIN', S)
verdict = ('colour' if r['pa'] < .05 and r['ppl'] < .05 and r['a'] > r['b'] else
           'place' if r['pb'] < .05 and r['a'] < r['b'] / 2 else 'cannot tell')
print('VERDICT:', verdict)

show('1 left-out and added only', sample(khipus, main, kinds=('skip', 'skip+add', 'add')))
show('2 two exact groups', sample(khipus, main, minimum=2))
show('3 broken used', sample(khipus, main, keep_broken=True))
show('4 no zero amounts', without(lambda gs: {c[2] for g in gs for c in g if amount[c[2]] == 0}))

head = []
for x in sample(khipus, main):
    x['regular'] = [[None] + r_[1:] for r_ in x['regular']]
    for g in x['irregular']:
        g['cells'] = [c for c in g['cells'] if c[0] != 0 and c[1] != 0]
    if informative(x):
        head.append(x)
show('5 first place left out', head)

def subtotals(gs):
    out = set()
    for g in gs:
        t = sum(amount[c[2]] for c in g)
        out |= {c[2] for c in g if len(g) >= 3 and amount[c[2]] > 0 and 2 * amount[c[2]] == t}
    return out
show('6 subtotals left out', without(subtotals))

def copies(gs):
    T = template(gs)
    if T is None:
        return set()
    seen, out = set(), set()
    for g in gs:
        regular = tuple(c[0] for c in g) == T
        key = (regular, tuple((c[0], amount[c[2]]) for c in g))
        if key in seen:
            out |= {c[2] for c in g}
        seen.add(key)
    return out
dedup = without(copies)
for x in dedup:
    x['regular'] = [r_ for r_ in x['regular'] if any(c is not None for c in r_)]
show('7 copied groups once', dedup)

show('8 plain colours only', [x for x in S if all(c.isalnum() for c in x['T'])])

for label, key in (('9 without family', 'fam'), ('9 without recorder', 'rec')):
    rs = [(v, fit([x for x in S if x[key] != v], 0)) for v in sorted({x[key] for x in S})]
    print('%s: a from %.3f to %.3f, family-sign p from %.4f to %.4f; lowest a without %s'
          % (label, min(q['a'] for _, q in rs), max(q['a'] for _, q in rs), min(q['pa'] for _, q in rs),
             max(q['pa'] for _, q in rs), min(rs, key=lambda t: t[1]['a'])[0]))

for kind in ('swap', 'skip', 'add', 'skip+add'):
    show('10 only ' + kind, sample(khipus, main, kinds=(kind,)), 0)
