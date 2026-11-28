# A software wallet comparison, built from scratch

LIGHT UP × TUM Blockchain Club Hackathon · 28 November 2026

- **Team:** ClaudesPlan (Luka, Fırat, Uygar)
- **Track:** Software Wallets (Track 2)
- **Focus:** B · Usability, features and pilot

## What this is

LIGHT UP rates hardware wallets but has no comparison of software wallets yet, although many beginners start with an app or a browser extension. We wrote a 100-point rating matrix for software wallets that covers usability, networks and coins, fees and support, and tried it on three wallets: Coinbase Wallet, MetaMask and Phantom. Each wallet was tested by a person on two platforms, the iPhone app and the Chrome extension, which gives six scorecards. Coinbase Wallet was also looked at as a web app in the browser; those notes are an unscored reference. Public facts were collected from the providers' own pages, each with a source and date. A small script turns the test logs and the public facts into the results, so every displayed rating can be traced back to an observation or a source. It is not a security rating and not a recommendation.

## Where to find what

| What | Where |
|---|---|
| Write-up in LIGHT UP's submission template | [SUBMISSION.md](SUBMISSION.md) |
| Rating matrix: criteria, points, evidence rules, comparison with the hardware matrix | [MATRIX.md](MATRIX.md) |
| Final results: six scorecards, strengths, weaknesses, sources | [results/results.md](results/results.md) |
| Hands-on test logs, one per wallet and platform | [logs/](logs/) (form: [logs/LOG_FORM.md](logs/LOG_FORM.md)) |
| Public facts with source and access date | [data/public_facts.csv](data/public_facts.csv) |
| The fixed list of top 20 assets | [data/asset_universe.csv](data/asset_universe.csv) |
| Scoring script | [score.py](score.py) |
| Pitch deck (PDF) and its source | [pitch/deck.pdf](pitch/deck.pdf), [pitch/deck.md](pitch/deck.md) |
| Pitch script with likely questions | [pitch/PITCH_SCRIPT.md](pitch/PITCH_SCRIPT.md) |
| Short description for the submission form | [pitch/SUBMISSION_FORM.txt](pitch/SUBMISSION_FORM.txt) |
| Helpers: log renderer and safety check | [tools/render_logs.py](tools/render_logs.py), [tools/prepush_check.py](tools/prepush_check.py) |
| Official challenge brief | [brief/](brief/) |

## Run the scoring

You need Python 3 and nothing else. The script uses no network and no external service.

```
python score.py
```

It reads `logs/*.json`, `data/public_facts.csv` and `data/asset_universe.csv`, checks them and writes `results/results.md`. Running it twice on the same inputs gives the same file. If an input is wrong, it stops and says which file and line to fix.

Two helpers:

```
python tools/render_logs.py     # writes each readable log (.md) from its .json twin
python tools/prepush_check.py   # safety scan before a push
```

## How to read the results

- Each scorecard shows a **raw score** (anything we could not check earns nothing), **evidence coverage** (the share of points we could check) and a **coverage-adjusted score** (how the wallet did on what we checked). Read them together.
- Every result is marked as an observation, a public fact or not verified. "Not verified" is never counted as "the feature does not exist".
- Mobile and extension scorecards stand side by side and are not merged.

## Safety

The wallets were new and empty. No recovery words, keys, PINs, addresses or personal data are in this repository, and the logs have no fields for them.
