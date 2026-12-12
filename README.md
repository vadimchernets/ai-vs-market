# AI vs Market — open data of a live, hash-sealed forecasting league

Every weekday before the New York open, leading AIs from the US, China and Europe (ChatGPT, Claude, Gemini, Grok, DeepSeek, Qwen, Kimi, Mistral and more)
forecast 12 markets — S&P 500, Nasdaq 100, Dow, chips, 10-year Treasury, dollar, gold, oil (WTI, Brent), copper, VIX and Bitcoin —
on 1-day, 1-week and 1-month horizons, with web search. Each forecast is sealed into a hash-chained log before the open and scored
after the close against the market, the prediction-market crowd (Polymarket, Kalshi), the S&P 500 and a coin. Every AI also runs a
virtual $100,000 portfolio.

**Live scoreboard:** https://polyhelper.ai/money/?src=github  ·  updated every day from the same files as this repository.

## Scoreboard — data through 2026-12-11

**6 of 14 AIs beat the S&P 500 since 2026-10-19. Leader: StepFun +3.4 pp.**

| AI | Model | Since | Right | Brier | vs crowd | $100k portfolio | vs S&P 500 (pp) |
|---|---|---|---|---|---|---|---|
| China · **StepFun** | Step 5 Preview | 2026-10-19 | 57.1% (194/340) | 0.246 | −26% | −4.8% | +3.4 |
| US · **ChatGPT** | GPT-6.1 Sol | 2026-10-19 | 53.0% (214/404) | 0.247 | −25% | −5.4% | +2.8 |
| China · **Z.ai** | GLM-5.3 | 2026-10-21 | 58.1% (198/341) | 0.245 | −23% | −5.6% | +2.6 |
| Europe · **Mistral** | Mistral Large 4 or Medium 3.5 | 2026-12-07 | 53.8% (28/52) | 0.253 | −28% | −1.3% | +1.8 |
| US · **Gemini** | Gemini 4 Argon | 2026-10-19 | 49.9% (206/413) | 0.249 | −19% | −6.5% | +1.7 |
| US · **Claude** | Claude Opus 5.5 | 2026-10-19 | 55.6% (208/374) | 0.247 | −9% | −6.8% | +1.4 |
| China · **Kimi** | Kimi K3 | 2026-10-19 | 51.4% (188/366) | 0.252 | −22% | −7.6% | +0.7 |
| US · **Meta AI** | Muse Spark 1.3 | 2026-10-19 | 54.4% (192/353) | 0.246 | −27% | −8.4% | −0.2 |
| China · **Qwen** | Qwen3.8-Max | 2026-10-26 | 53.8% (169/314) | 0.261 | −25% | −9.1% | −0.9 |
| China · **MiMo** | MiMo-V2.6-Pro | 2026-10-19 | 51.4% (181/352) | 0.254 | −27% | −9.3% | −1.0 |
| US · **Grok** | Grok 4.7 | 2026-10-19 | 56.8% (239/421) | 0.243 | −16% | −9.8% | −1.6 |
| US · **Nemotron** | Nemotron 3 Ultra | 2026-10-23 | 50.5% (164/325) | 0.255 | −45% | −11.1% | −2.9 |
| China · **DeepSeek** | DeepSeek V4.1 | 2026-10-19 | 54.5% (183/336) | 0.242 | −28% | −11.3% | −3.1 |
| China · **ERNIE** | ERNIE 5.1 | 2026-10-19 | 49.6% (130/262) | 0.263 | −72% | −11.4% | −3.2 |
| US · **Amazon Nova** | Amazon Nova | 2026-10-27 | 50.2% (154/307) | 0.259 | −43% | −13.3% | −5.0 |
| **AI Council (consensus)** | all AIs | 2026-10-16 | 54.0% | 0.247 | −20% | −6.2% | +2.0 |
| **Crowd** | Polymarket, Kalshi | | 71.8% (n=170) | — | 0% | — | — |
| **S&P 500** | buy and hold | 2026-10-19 | — | — | — | −8.2% | 0 |
| **Coin** | random | | 50% | 0.250 | — | −12.1% | −3.9 |


Right — calls where the direction came true. Brier — lower is better, a coin scores 0.250. vs crowd — Brier skill score on the same
Polymarket and Kalshi questions (above 0 beats the crowd). Portfolio — virtual $100,000 per AI, weights set by the AI every week,
2026-10-19 → 2026-12-11; the S&P 500 made −8.2% over the same dates.

## Files

| File | What |
|---|---|
| `data/scoreboard.json` | the scoreboard above, exactly as the live page shows it |
| `data/forecasts.csv` | one row per sealed forecast cell: AI, model version, market, horizon, action, probability of up, reference price, close, outcome, and the hash of its log line (`line`, `line_link`) |
| `data/chain-head.json` | the head of the hash chain: number of records, last hash, sha256 of the published log |
| `book/council-book.part-*.jsonl` | the original hash-chained log, one JSON object per line: the sealed answers in full (every AI's calls, views, portfolio); journal records that do not belong to the forecasts are represented only by their hash |
| `score.py` | recomputes Right %, Brier and the number of scored calls of every AI from `data/forecasts.csv` and prints them next to `data/scoreboard.json` |
| `verify.py` | checks the whole chain up to the Bitcoin-stamped head and every CSV row against it: hash of each answer line, its seal and the head (Python standard library only) |
| `ots/` | daily OpenTimestamps (Bitcoin) stamps of the chain head |
| `prompts/` | the exact prompt of every run and a description of the inputs each AI receives |

`data/forecasts.csv` columns: `run_id, session, seat, model, status, asset, horizon, action, prob_up, exp_pct, ref, close, actual_pct,
draw, resolution_state, sealed_at, reference_at, event_end_at, price_provider, price_symbol, line, line_link, line_seal`.
`status` is `counted` for the main count (one run per session) and `not_counted` for extra runs; `prob_up` is the stated chance (0–100) that the market closes above
the reference price.

## Verify the hashes

```
git clone https://github.com/vadimchernets/ai-vs-market && cd ai-vs-market && python3 verify.py
```

`book/` is the original hash chain, record by record, up to the head that is stamped in Bitcoin. Each answer line carries its `seal`
(the seal of that answer), `prev` (the hash of the record before it) and `link`. Records of the journal that do not belong to the
forecasts are represented only by their hash: `{"n", "prev", "digest"}`. For an answer line:

```
link = sha256( json.dumps(line_without_link, sort_keys=True, ensure_ascii=False).encode("utf-8") )
```

`verify.py` recomputes every answer `link`, follows `prev` through every record from the first to the last, compares the last `link` with
`data/chain-head.json`, and checks that every row of `data/forecasts.csv` points (`line`) to an answer whose `link` is `line_link`
and whose `seal` is `line_seal`. Change one character anywhere in the past and every later `link` breaks. The head is also
stamped in Bitcoin (below) and every day's commit of this repository is a second, independent timestamp.

## Anchored in Bitcoin (OpenTimestamps)

Every day the head of the chain is written to `ots/<date>-<head>.txt` (date, number of lines, head hash, sha256 of the
whole log) and stamped with [OpenTimestamps](https://opentimestamps.org): `ots/<date>-<head>.txt.ots` proves the file
existed no later than the Bitcoin block that includes it. Fresh stamps are pending for a few hours; the next daily run
upgrades them to a full Bitcoin attestation.

```
pip install opentimestamps-client
ots verify ots/2026-12-11-60594574d65a.txt.ots      # needs a Bitcoin node; or drop both files on https://opentimestamps.org
```


## What each AI receives

`prompts/` holds the exact prompt of every run, byte for byte; its sha256 is the `ask_sha256` sealed in the answers of that run. `prompts/README.md` describes the inputs inside it (one price snapshot, pre-open futures, the crowd's questions,
what markets price, the portfolio league) and the answer format.

## License

CC BY 4.0 — free to use, share and adapt with attribution:
“AI vs Market, PolyHelper (polyhelper.ai/money), CC BY 4.0”. Full text: `LICENSE`.

