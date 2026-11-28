# Hands-on test log: Phantom, Chrome browser extension

**Never write seed words, keys, PINs or full addresses here.**

One log per wallet and platform, in the format of LIGHT UP's hands-on test log. It contains only what the tester saw. This file is generated from its twin `.json` file by `python tools/render_logs.py`.

Software Wallets (Track 2) · Phantom · 2026-11-28 · MacBook Pro M4 Pro, macOS Sequoia 15.7.4 · Chrome browser extension

| Field | Entry |
|---|---|
| Tester | extension tester |
| Browser and version | Chrome (version not recorded) |
| App or extension version | [TODO — HUMAN OBSERVATION REQUIRED] |
| Exact product name in the store | [TODO — HUMAN OBSERVATION REQUIRED] |
| Order of testing today (1st, 2nd, 3rd) | 3 |
| Start and end time of the whole test | 15:30 to 15:45 |
| Total minutes for this wallet | 15 |

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| 1. Download | [TODO — HUMAN OBSERVATION REQUIRED] | Started with "Add to Chrome". | Nowhere. |
| 2. Installation | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | Nowhere. |
| 3. Wallet creation | [TODO — HUMAN OBSERVATION REQUIRED] | Created by connecting a Google account and setting a password. | Nowhere. |
| 4. Backup guidance | [TODO — HUMAN OBSERVATION REQUIRED] | No backup step at all was shown during setup. The wallet checked no backup. | Nowhere. |
| 5. First receiving address | [TODO — HUMAN OBSERVATION REQUIRED] | About 10 minutes after "Add to Chrome", from clock times, no stopwatch. The whole test ran from 15:30 to 15:45. Receive list: Solana, Ethereum, Bitcoin, Robinhood Chain, BNB Chain, Arc, Base, Polygon. Not seen: XRP, XLM, DOGE, LTC. | Nowhere. |
| 6. Finding the sending fee display | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. Send opens an asset search, which is empty because the wallet is empty. The network fee could not be seen either. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 7. Finding the swap fee | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 8. Switching the interface to German | [TODO — HUMAN OBSERVATION REQUIRED] | German is available. The tester did not say whether every screen is in German. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 9. Finding customer support | [TODO — HUMAN OBSERVATION REQUIRED] | 3 clicks: Settings, then Help. Support channels seen: the help section in Settings. | [TODO — HUMAN OBSERVATION REQUIRED] |

## Fixed answers (these are scored)

| Question | Answer |
|---|---|
| Time from install tap to first receiving address | No stopwatch time. ESTIMATE: about 10 min (from clock times, no stopwatch; the whole test ran 15:30 to 15:45). Scored at the slowest time this allows, 11:00. |
| Of that, time spent on the backup step | [TODO — HUMAN OBSERVATION REQUIRED] |
| Interruptions not caused by the wallet (left out of the time) | [TODO — HUMAN OBSERVATION REQUIRED] |
| How the new wallet was created | e-mail or social login |
| Backup guidance | none |
| Was a way to skip or postpone the backup offered? | [TODO — HUMAN OBSERVATION REQUIRED] |
| Did the wallet check the backup? | not applicable (no recovery phrase) |
| User interface | clear |
| Sending fee before confirming | blocked: empty wallet |
| Changing the network fee | blocked: empty wallet |
| Swap costs before confirming | blocked: empty wallet |
| German interface | available, extent not specified by the tester (scored as partly) |
| How the interface was switched to German | [TODO — HUMAN OBSERVATION REQUIRED] |
| Help or support inside the app | found in 3 steps or fewer |
| Number of taps or clicks to reach help | 3 |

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
| Backup option the wallet pushed | [TODO — HUMAN OBSERVATION REQUIRED] |
| Backup method used | none |

## Other observations (not scored)

- Backup check: the wallet checked nothing. It is recorded as not applicable because the tested route (Google login) shows no recovery phrase, the same rule as for the other login-based setups.
- The Receive list in the extension showed 8 networks and no HyperEVM. The mobile app of the same wallet listed HyperEVM as well. The score still counts HyperEVM from the official network page, because the Receive rule covers only the seven checklist coins.
- The log does not say whether another way to create the wallet was offered before the Google login. The scorecard is scored on the route the tester ran.

## Overall impression

- User interface: clear
- What worked well: Setting up and using the app.
- What a beginner would struggle with: Possibly finding the way through some of the settings.
- Problems and interruptions: None. The tester got stuck nowhere.
- What you could not test, and why: Sending, because the wallet had no balance. Network fee and swap costs for the same reason.
