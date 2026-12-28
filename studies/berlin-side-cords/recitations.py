"""Look for consecutive numerals in the Spanish portions of the 72 recitations."""
import csv
import re
import sys
from collections import defaultdict
from html import unescape
from pathlib import Path

index = defaultdict(list)
count = 0
for j in range(1, 73):
    page = Path(sys.argv[1]) / f"m_{j:02}.html"
    src = page.read_text(encoding="utf-8").split("Spanish Sentences", 1)[1].split("English Sentences", 1)[0]
    sentences = re.findall(r'<small>(\d+)&nbsp;.*?</small></td><td[^>]*>(.*?)</td>', src, re.S)
    count += len(sentences)
    tokens = [(int(x), int(n)) for n, s in sentences
              for x in re.findall(r'\d+', unescape(re.sub('<[^>]+>', ' ', s)))]
    values = [v for v, n in tokens]
    for i, (v, n) in enumerate(tokens):
        for width in range(1, min(7, len(tokens)-i)+1):
            index[tuple(values[i:i+width])].append((page.stem, n, tokens[i+width-1][1]))

print("Sentences", count)
for v in (268, 445, 535, 335):
    print(v, index[v,])
with Path(__file__).with_name("rows.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for name in ("opening", "final", "UR233", "UR232"):
    across = [[int(r[f"{name}_{i}"] or 0) for i in range(1, 6)] for r in rows]
    down = [col for j in range(3) for col in zip(*across[j::3])]
    for direction, lines in [("across", across), ("down", down)]:
        hits = []
        for line in lines:
            seq = tuple(v for v in line if v)
            for i in range(len(seq)):
                for j in range(i+3, len(seq)+1):
                    hits.extend((seq[i:j], match) for match in index.get(seq[i:j], []))
        print(name, direction, "longest", max((len(x) for x, m in hits), default="<3"),
              [(x, m) for x, m in hits if len(x) >= 4])
