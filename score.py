#!/usr/bin/env python3
"""Recompute the per-AI scoreboard figures from data/forecasts.csv alone and compare them with data/scoreboard.json. Standard library only.

    python3 score.py

Rule (1-day cells, as on the live scoreboard): a cell is scored when its status is `counted`, it is resolved, and the move was not a draw.
outcome = 1 if actual_pct > 0 else 0.  Brier = mean of (prob_up/100 - outcome)^2 over scored cells.
Right % = share of scored cells with prob_up != 50 where (prob_up > 50) equals the outcome (a stated 50 counts in Brier, not in Right).
The portfolio figures need the weights and prices of the portfolio lines and are not recomputed here.
"""
import csv, collections, json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    sb = json.load(open(os.path.join(HERE, "data", "scoreboard.json"), encoding="utf-8"))
    through = sb["data_through_session"]
    acc = collections.defaultdict(lambda: [0, 0, 0.0, 0])
    with open(os.path.join(HERE, "data", "forecasts.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if (r["status"] != "counted" or r["horizon"] != "1d" or r["resolution_state"] != "resolved" or r["draw"] == "True"
                    or r["session"] > through or r["prob_up"] == "" or r["actual_pct"] == ""):
                continue
            p, o = float(r["prob_up"]), 1 if float(r["actual_pct"]) > 0 else 0
            a = acc[r["seat"]]
            a[3] += 1
            a[2] += (p / 100 - o) ** 2
            if p != 50:
                a[0] += 1
                a[1] += (p > 50) == bool(o)
    print(f"{'AI':10} {'n':>11} {'right %':>15} {'Brier':>17}   (csv | scoreboard)")
    for x in sb["rows"]:
        n, hits, bs, nb = acc[x["seat"]]
        right = round(100 * hits / n, 1) if n else None
        br = round(bs / nb, 4) if nb else None
        print(f"{x['seat']:10} {n:5d}|{x['n']:<5d} {right!s:>7}|{x['right_pct']!s:<7} {br!s:>8}|{x['brier']!s:<8}")


if __name__ == "__main__":
    main()
