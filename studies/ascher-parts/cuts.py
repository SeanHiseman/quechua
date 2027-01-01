"""Height cuts for every khipu of the Ascher databook, written down before their notes are read. Run: python studies/ascher-parts/cuts.py"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "knot-direction", "knot-height")]
from height import can_split, load, parts

if __name__ == "__main__":
    data = {k: g for k, g in load().items() if k.startswith(("AS", "UR1")) and len(k.rstrip("ABCDEFGH")) in (5, 6) and can_split(g)}
    with Pool(6) as pool:
        r = pool.map(parts, [(k, g, 1000, 1) for k, g in data.items()], 2)
    out = {k: {"cut": s[2], "p": round((1+sum(x >= s[0]-1e-9 for x in f))/1001, 4)} for k, s, f in r if s[2]}
    (HERE / "cuts.json").write_text(json.dumps(out, indent=0, sort_keys=True), encoding="utf-8", newline="\n")
    print(len(out), "khipus written, not shown")
