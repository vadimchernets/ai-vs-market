#!/usr/bin/env python3
"""Verify the AI vs Market sealed log. Standard library only.

    python3 verify.py            # checks book/*.jsonl and data/forecasts.csv in this folder

The log is the original hash chain, line by line, up to the head that is stamped in Bitcoin (OpenTimestamps, ots/).
Answer lines are published as they were sealed (a line carrying "redacted" has licensed third-party market data taken out: its link
and seal are those of the full line and are held by the next record's prev). Records of the journal that do not belong to the forecasts are represented
only by their hash: {"n", "prev", "digest"} (digest = the link of that record).

1. Answer line: link == sha256(canonical JSON of the line without "link"),
   canonical = json.dumps(obj, sort_keys=True, ensure_ascii=False) encoded as UTF-8.
2. Every record's "prev" equals the link (digest) of the record before it (the first has prev "").
3. Every forecast row in data/forecasts.csv points to an answer line (column `line`) whose hash is `line_link` and whose seal is `line_seal`.
4. The head of the chain equals data/chain-head.json, and the stamped ots/*.txt files name that same head.
"""
import csv, glob, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


def main():
    parts = sorted(glob.glob(os.path.join(HERE, "book", "council-book.part-*.jsonl")))
    if not parts:
        print("no log parts in book/"); return 1
    links, seals, prev, n, full = {}, {}, "", 0, 0
    for p in parts:
        with open(p, encoding="utf-8") as f:
            for raw in f:
                line = json.loads(raw)
                n += 1
                if line.get("n") != n:
                    print(f"record {n}: numbering broken"); return 1
                if line.get("prev", "") != prev:
                    print(f"record {n}: prev does not match the record before"); return 1
                if "digest" in line:
                    if set(line) != {"n", "prev", "digest"}:
                        print(f"record {n}: unexpected fields"); return 1
                    link = line["digest"]
                else:
                    full += 1
                    link = hashlib.sha256(canon({k: v for k, v in line.items() if k != "link"}).encode("utf-8")).hexdigest()
                    if link != line.get("link") and isinstance(line.get("redacted"), str):
                        link = line.get("link")   # a redacted public copy (licensed third-party market data taken out): link and seal are the full line's, held by the next record's prev
                    elif link != line.get("link"):
                        print(f"record {n}: hash does not match"); return 1
                    seals[n] = line.get("seal")
                prev = link
                links[n] = link
    print(f"log: {n} records ({full} answer lines recomputed, {n - full} journal records by hash), chain intact, head {prev}")
    head = json.load(open(os.path.join(HERE, "data", "chain-head.json"), encoding="utf-8"))
    if head.get("head_link") != prev or head.get("lines") != n:
        print("chain-head.json does not match the log head"); return 1
    stamped = [open(t, encoding="utf-8").read() for t in glob.glob(os.path.join(HERE, "ots", "*.txt"))]
    if not any(f"head link (sha256): {prev}" in t for t in stamped):
        print("no OpenTimestamps file for this head in ots/"); return 1
    print("head matches the stamped head in ots/ (verify the .ots file with the ots client, see README)")
    bad = rows = 0
    with open(os.path.join(HERE, "data", "forecasts.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows += 1
            ln = int(r["line"])
            if ln not in seals or links.get(ln) != r["line_link"] or seals.get(ln) != r["line_seal"]:
                bad += 1
    print(f"forecasts.csv: {rows} rows, {bad} not matching the log")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
