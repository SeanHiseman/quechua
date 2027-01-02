"""Fake amounts for comparing the two programs: on each khipu, permute the amounts among its pendants."""
import random, sqlite3

def shuffled(db, seed=11):
    """cord id -> amount, permuted within each khipu among pendants (level 1, any classification)."""
    c = sqlite3.connect(db)
    total = {}
    for cid, v in c.execute('select CORD_ID, knot_value_type from knot'):
        total[cid] = total.get(cid, 0) + (v or 0)
    khipu = {}
    for k, cid in c.execute('select KHIPU_ID, CORD_ID from cord where CORD_LEVEL=1 order by KHIPU_ID, CORD_ID'):
        khipu.setdefault(k, []).append(cid)
    rng, out = random.Random(seed), {}
    for k in sorted(khipu):
        v = [total.get(i, 0) for i in khipu[k]]
        rng.shuffle(v)
        out.update(zip(khipu[k], v))
    return out
