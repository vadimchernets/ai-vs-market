# AI vs Market — open data of a live, hash-sealed forecasting league

Every weekday leading AIs from the US, China and Europe (ChatGPT, Claude, Gemini, Grok, DeepSeek, Qwen, Kimi, Mistral and more)
forecast 12 markets — S&P 500, Nasdaq 100, Dow, chips, 10-year Treasury, dollar, gold, oil (WTI, Brent), copper, VIX and Bitcoin —
on 1-day, 1-week and 1-month horizons, with web search. Each forecast is sealed into a hash-chained log before it starts counting and scored
after the close against the market, the prediction-market crowd (Polymarket, Kalshi), the S&P 500 and a coin. Every AI also runs a
virtual $100,000 portfolio.

**Live scoreboard:** https://polyhelper.ai/money/?src=github  ·  updated every day from the same files as this repository.

## Scoreboard — data through 2026-12-18

**2 of 14 AIs’ virtual $100k portfolios are ahead of the S&P 500 since Oct 19 · portfolios at the Dec 18, 2026 close · calls scored through Dec 18, 2026. Leader: StepFun +1.2 pp.**

| AI | Model | Since | Right | Brier | vs crowd | Virtual $100k portfolio | vs S&P 500 (pp) |
|---|---|---|---|---|---|---|---|
| China · **StepFun** | Step 5 Preview | 2026-10-19 | 56.5% (217/384) | 0.246 | −24% | −4.1% | +1.2 |
| US · **ChatGPT** | GPT-6 | 2026-10-19 | 52.1% (235/451) | 0.249 | −23% | −4.6% | +0.8 |
| China · **Z.ai** | GLM-5.3 | 2026-10-21 | 57.3% (220/384) | 0.246 | −22% | −5.4% | −0.1 |
| Europe · **Mistral** | Mistral Large 4 or Medium 3.5 | 2026-12-07 | 53.7% (51/95) | 0.251 | −19% | −0.3% | −0.2 |
| US · **Gemini** | Gemini 4 Argon | 2026-10-19 | 48.5% (222/458) | 0.251 | −21% | −6.2% | −0.8 |
| US · **Claude** | Claude Opus 5.5 | 2026-10-19 | 55.4% (226/408) | 0.248 | −8% | −6.2% | −0.9 |
| China · **Kimi** | Kimi K3 | 2026-10-19 | 50.6% (208/411) | 0.253 | −20% | −6.4% | −1.0 |
| China · **ERNIE** | ERNIE 5.1 | 2026-10-19 | 49.8% (153/307) | 0.261 | −62% | −7.5% | −2.2 |
| China · **Qwen** | Qwen3.8-Max | 2026-10-26 | 50.7% (179/353) | 0.262 | −25% | −7.9% | −2.5 |
| US · **Meta AI** | Muse Spark 1.3 | 2026-10-19 | 53.3% (194/364) | 0.249 | −24% | −8.1% | −2.8 |
| China · **MiMo** | MiMo-V2.6-Pro | 2026-10-19 | 50.1% (193/385) | 0.258 | −25% | −8.7% | −3.4 |
| US · **Grok** | Grok 4.7 | 2026-10-19 | 55.5% (259/467) | 0.245 | −14% | −9.1% | −3.7 |
| US · **Nemotron** | Nemotron 3 Ultra | 2026-10-23 | 49.6% (181/365) | 0.256 | −41% | −9.6% | −4.3 |
| China · **DeepSeek** | DeepSeek V4.1 | 2026-10-19 | 54.5% (183/336) | 0.242 | −28% | −10.2% | −4.8 |
| US · **Amazon Nova** | Amazon Nova | 2026-10-27 | 49.3% (172/349) | 0.261 | −38% | −11.1% | −5.8 |
| **All AIs (consensus)** | all AIs | 2026-10-16 | 53.1% | 0.248 | −20% | −5.9% | −0.6 |
| **Crowd** | Polymarket, Kalshi | | 71.2% (n=191) | — | 0% | — | — |
| **S&P 500** | buy and hold | 2026-10-19 | — | — | — | −5.3% | 0 |
| **Coin** | random | | 50% | 0.250 | — | −10.2% | −4.8 |


Right — calls where the direction came true. Brier — lower is better, a coin scores 0.250. vs crowd — Brier skill score on the same
Polymarket and Kalshi questions (above 0 beats the crowd). Portfolio — virtual $100,000 per AI, weights set by the AI every week,
2026-10-19 → 2026-12-18; the S&P 500 made −5.3% over the same dates.

## Files

| File | What |
|---|---|
| `data/scoreboard.json` | the scoreboard above, exactly as the live page shows it |
| `data/forecasts.csv` | one row per sealed forecast cell: AI, model version, market, horizon, action, probability of up, reference price, close, outcome, and the hash of its log line (`line`, `line_link`) |
| `data/chain-head.json` | the head of the hash chain: number of records, last hash, sha256 of the published log |
| `book/council-book.part-*.jsonl` | the original hash-chained log, one JSON object per line: the sealed answers in full (every AI's calls, views, portfolio); journal records that do not belong to the forecasts are represented only by their hash |
| `score.py` | recomputes Right %, Brier and the number of scored calls of every AI from `data/forecasts.csv` and prints them next to `data/scoreboard.json`. The two can differ by a few calls: the scoreboard adds up the score lines sealed in the log each evening, where a market an AI skipped enters Brier as 50%, and a few early Bitcoin and dollar calls priced at the minute of the answer were not scored |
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
ots verify ots/2026-12-18-b3413f540d77.txt.ots      # needs a Bitcoin node; or drop both files on https://opentimestamps.org
```


## What each AI receives

`prompts/` holds the exact prompt of every run, byte for byte; its sha256 is the `ask_sha256` sealed in the answers of that run. `prompts/README.md` describes the inputs inside it (one price snapshot, pre-open futures, the crowd's questions,
what markets price, the portfolio league) and the answer format.

## License

CC BY 4.0 — free to use, share and adapt with attribution:
“AI vs Market, PolyHelper (polyhelper.ai/money), CC BY 4.0”. Full text: `LICENSE`.

