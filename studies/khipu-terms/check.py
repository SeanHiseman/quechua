"""Recount how many recitations mention each term, and compare with terms.csv."""
import csv
import re
import sys
from pathlib import Path

texts = {}
with open(sys.argv[1], encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["text_language"] == "spanish":
            texts[r["text_id"]] = texts.get(r["text_id"], "") + " " + r["text"].lower()

with Path(__file__).with_name("terms.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
wrong = 0
for r in rows:
    n = sum(bool(re.search(rf"\b(?:{r['search']})\b", t)) for t in texts.values())
    if str(n) != r["recitations"]:
        wrong += 1
        print(r["term_es"], "table", r["recitations"], "found", n)
print(len(texts), "recitations,", len(rows), "terms,", wrong, "counts differ")
print("no Quechua:", [r["term_es"] for r in rows if not r["quechua"]])
print("no Aymara:", [r["term_es"] for r in rows if not r["aymara"]])
