#!/usr/bin/env python3
"""Verify the AI vs Market sealed log. Standard library only.

    python3 verify.py            # checks book/*.jsonl and data/forecasts.csv in this folder

1. Every line of the log: link == sha256(canonical JSON of the line without "link"),
   canonical = json.dumps(obj, sort_keys=True, ensure_ascii=False) encoded as UTF-8.
2. Every line's "prev" equals the "link" of the line before it (the first line has prev "").
3. Every forecast row in data/forecasts.csv points to an answer line (column `line`) whose hash is `line_link` and whose seal is `line_seal`.
4. The head of the chain equals data/chain-head.json.
"""
import csv, glob, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


def main():
    parts = sorted(glob.glob(os.path.join(HERE, "book", "council-book.part-*.jsonl")))
    if not parts:
        print("no log parts in book/"); return 1
    links, seals, prev, n = {}, {}, "", 0
    for p in parts:
        with open(p, encoding="utf-8") as f:
            for raw in f:
                line = json.loads(raw)
                n += 1
                link = hashlib.sha256(canon({k: v for k, v in line.items() if k != "link"}).encode("utf-8")).hexdigest()
                if link != line.get("link"):
                    print(f"line {line.get('n')}: hash does not match"); return 1
                if line.get("prev", "") != prev:
                    print(f"line {line.get('n')}: prev does not match the line before"); return 1
                prev = link
                links[line["n"]] = link
                seals[line["n"]] = line.get("seal")
    print(f"log: {n} lines, chain intact, head {prev}")
    head = json.load(open(os.path.join(HERE, "data", "chain-head.json"), encoding="utf-8"))
    if head.get("head_link") != prev:
        print("chain-head.json does not match the log head"); return 1
    bad = rows = 0
    with open(os.path.join(HERE, "data", "forecasts.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows += 1
            ln = int(r["line"])
            if links.get(ln) != r["line_link"] or seals.get(ln) != r["line_seal"]:
                bad += 1
    print(f"forecasts.csv: {rows} rows, {bad} not matching the log")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
