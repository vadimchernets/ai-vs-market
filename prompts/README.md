# What each AI receives

Every run sends **one identical prompt** to every AI in the league. The files here are those prompts, byte for byte:
`<run_id>.md` is the exact text whose sha256 is the `ask_sha256` of that run's answers in the sealed log
(`book/council-book.part-*.jsonl`). Check one yourself:

```
python3 -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" prompts/2026-12-04-am.md
grep -h '"run_id": "2026-12-04-am"' book/*.jsonl | grep -o '"ask_sha256": "[0-9a-f]*"' | sort -u
```

`index.json` lists every run with its `ask_sha256` and the time the run was sealed.

## Inputs inside the prompt

- **Snapshot table** — one price snapshot for all AIs: 12 indicators (S&P 500, Nasdaq-100, Dow, chip index, 10-year
  Treasury yield, dollar index, VIX, gold, WTI, Brent, copper, Bitcoin) with price, day / week / month change, 52-week
  range and the UTC time of each quote. The AIs are told to use these prices and not to look up others.
- **Pre-open futures** (ES, NQ, YM, RTY) as context, not scored.
- **Crowd questions** — the exact yes/no questions of Polymarket and Kalshi for the same day (wording only, no price):
  each AI gives its own probability, which is later compared with the crowd's price.
- **What markets price now** — e.g. Fed decision and CPI odds, as context.
- **Portfolio league** — the standing of every virtual $100,000 account; each AI sees its own positions, cash and
  last trades, and may rebalance (weekly review day) or hold.
- **The task** — for each indicator: an action from a fixed list, the probability that it closes above the reference
  price, expected move, target and invalidation level on 1-day, 1-week, 1-month and 6-month horizons plus a one-year view
  in words; at least 3 fresh web searches with cited URLs.
- **Answer format** — one JSON block with a fixed schema (shown at the end of each prompt), ending with `END-COUNCIL`.

The reference price is the 09:30 ET open of the session (Bitcoin: the minute of the seal). Each AI runs at its maximum
reasoning setting with web search on; the model version that answered is recorded in `data/forecasts.csv` (`model`).
