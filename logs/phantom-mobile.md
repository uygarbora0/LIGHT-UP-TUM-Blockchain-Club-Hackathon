# Hands-on test log: Phantom, mobile app

**Never write seed words, keys, PINs or full addresses here.**

One log per wallet and platform, in the format of LIGHT UP's hands-on test log. It contains only what the tester saw. This file is generated from its twin `.json` file by `python tools/render_logs.py`.

Software Wallets (Track 2) · Phantom · 2026-11-28 · iPhone 12, iOS 27.2.1 · mobile app

| Field | Entry |
|---|---|
| Tester | mobile tester |
| App or extension version | 26.43.1 |
| Exact product name in the store | Phantom (as written by the tester; version read under Settings, About Phantom) |
| Order of testing today (1st, 2nd, 3rd) | 2 |
| Start and end time of the whole test | about 14:05 to about 14:10 (setup), plus a short look around at 15:03 to 15:04 |
| Total minutes for this wallet | 5 |

How this log was entered: Header, timing, backup, Receive list and fee screens are from the tester's log. The log text that was passed on ended after the fee screens, so the German interface, the number of steps to help and the interface rating are open. The other observations are from the tester's notes as passed on by the team.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| 1. Download | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] |
| 2. Installation | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] |
| 3. Wallet creation | [TODO — HUMAN OBSERVATION REQUIRED] | One wallet, created with a social login. The welcome screen offers only "Continue with Apple", "Continue with Google" or "Import Wallet" (import a recovery phrase or private key, or connect a Ledger). There is no option to create a new recovery phrase yourself. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 4. Backup guidance | 0 | No backup step during setup. The wallet is tied to the Apple or Google login. A 24-word recovery phrase exists and can be viewed later under Account, "Show Recovery Phrase". There was no prompt for it during setup. It was not written down. The wallet did not check any backup. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 5. First receiving address | [TODO — HUMAN OBSERVATION REQUIRED] | About 5 minutes after the install tap, taken slowly. From clock times of about 14:05 to about 14:10, no stopwatch. Receive, "Change Network" lists: Solana, Ethereum, Bitcoin Taproot, Bitcoin Native Segwit, Robinhood Chain, BNB Chain, Arc, Base, Polygon, HyperEVM "Lite". There is a separate "Cash" balance with its own receive QR code. Not offered: XRP, XLM, DOGE, LTC. | Two Bitcoin address types (Taproot and Native Segwit) with no explanation of the difference. |
| 6. Finding the sending fee display | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 7. Finding the swap fee | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 8. Switching the interface to German | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] |
| 9. Finding customer support | [TODO — HUMAN OBSERVATION REQUIRED] | Help is an AI chat bot that states its answers may be inaccurate. The number of taps to reach it is not recorded. | [TODO — HUMAN OBSERVATION REQUIRED] |

## Fixed answers (these are scored)

| Question | Answer |
|---|---|
| Time from install tap to first receiving address | No stopwatch time. ESTIMATE: about 5 min (clock times about 14:05 to about 14:10, taken slowly, no stopwatch). Scored at the slowest time this allows, 6:00. |
| Of that, time spent on the backup step | 0:00 |
| Interruptions not caused by the wallet (left out of the time) | none |
| How the new wallet was created | e-mail or social login |
| Backup guidance | none |
| Was a way to skip or postpone the backup offered? | yes |
| Did the wallet check the backup? | not applicable (no recovery phrase) |
| User interface | [TODO — HUMAN OBSERVATION REQUIRED] |
| Sending fee before confirming | blocked: empty wallet |
| Changing the network fee | blocked: empty wallet |
| Swap costs before confirming | blocked: empty wallet |
| German interface | [TODO — HUMAN OBSERVATION REQUIRED] |
| How the interface was switched to German | [TODO — HUMAN OBSERVATION REQUIRED] |
| Help or support inside the app | [TODO — HUMAN OBSERVATION REQUIRED] |
| Number of taps or clicks to reach help | [TODO — HUMAN OBSERVATION REQUIRED] |

## Coins offered under "Receive"

An observation. It comes before what the provider's website says.

| Coin | Offered under Receive? |
|---|---|
| Bitcoin (BTC) | yes |
| Ethereum (ETH) | yes |
| Solana (SOL) | yes |
| XRP | no |
| Stellar (XLM) | no |
| Dogecoin (DOGE) | no |
| Litecoin (LTC) | no |

## Extra notes (not scored)

| Question | Answer |
|---|---|
| Backup options the wallet offered | none |
| Backup option the wallet pushed | other |
| Backup method used | none |

## Other observations (not scored)

- Backup check: the tester answered "no", the wallet checked nothing. It is recorded as not applicable because the tested route shows no recovery phrase, the same rule as for the other login-based setup.
- The option the wallet pushed was the Apple or Google login: these are the only two main buttons on the welcome screen.
- The profile is public by default (username, followers, trading volume), and the app suggests linking X or TikTok. This is a privacy question for a future security section.
- The app includes prediction features: "Predict" with live football and a 1-minute BTC "Up or Down" timer. The home screen is focused on trading.
- Two Bitcoin address types are offered, Taproot and Native Segwit, without an explanation of the difference.
- Help is an AI chat bot that states its answers may be inaccurate.

## Overall impression

- User interface: [TODO — HUMAN OBSERVATION REQUIRED]
- What worked well: [TODO — HUMAN OBSERVATION REQUIRED]
- What a beginner would struggle with: [TODO — HUMAN OBSERVATION REQUIRED]
- Problems and interruptions: None reported. No interruptions.
- What you could not test, and why: Sending fee, adjustable fee and swap costs: blocked by the empty wallet.
