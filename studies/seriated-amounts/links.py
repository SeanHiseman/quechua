"""Classes of the khipus in published sum links between khipus (part -> total), under the rules of RULES.md."""
import sqlite3, clindaniel
from clindaniel import load, classify

LINKS = [('UR063', 'UR068', 'Urton and Brezine 2005, Puruchuco'), ('UR068', 'UR067', 'Urton and Brezine 2005, Puruchuco'),
         ('UR278', 'UR266', 'dariodemh/quipus, Inkawasi'), ('UR278', 'UR275', 'dariodemh/quipus, Inkawasi'),
         ('UR273A', 'UR266', 'dariodemh/quipus, Inkawasi'), ('UR273B', 'UR266', 'dariodemh/quipus, Inkawasi'),
         ('UR270', 'UR274B', 'dariodemh/quipus, Inkawasi (proposed there)'), ('AS149', 'AS143', 'VladimirMoor/khipu-links')]
kh, main = load()
ids = {(m.get('INVESTIGATOR_NUM') or '').strip(): k for k, m in main.items()}
for part, total, source in LINKS:
    c = [classify(kh[ids[x]]) if ids.get(x) in kh else 'not in database' for x in (part, total)]
    print('%-7s %-15s -> %-7s %-15s %s' % (part, c[0], total, c[1], source))
