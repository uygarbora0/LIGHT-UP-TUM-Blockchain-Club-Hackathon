# Hands-on test log: Coinbase Wallet, mobile app

**Never write seed words, keys, PINs or full addresses here.**

One log per wallet and platform, in the format of LIGHT UP's hands-on test log. It contains only what the tester saw. This file is generated from its twin `.json` file by `python tools/render_logs.py`.

Software Wallets (Track 2) · Coinbase Wallet · 2026-11-28 · iPhone 12, iOS 27.2.1 · mobile app

| Field | Entry |
|---|---|
| Tester | mobile tester |
| App or extension version | 30.22.4 |
| Exact product name in the store | Coinbase Wallet: Trade to Win |
| Order of testing today (1st, 2nd, 3rd) | [TODO — HUMAN OBSERVATION REQUIRED] |
| Start and end time of the whole test | [TODO — HUMAN OBSERVATION REQUIRED] to [TODO — HUMAN OBSERVATION REQUIRED] |
| Total minutes for this wallet | [TODO — HUMAN OBSERVATION REQUIRED] |

How this log was entered: Entered from the tester's notes as passed on by the team. The tester's full log text was not available when this file was written, so every field the notes do not state is left open.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| 1. Download | [TODO — HUMAN OBSERVATION REQUIRED] | Store name is "Coinbase Wallet: Trade to Win". Before the wallet test, about 14 minutes went into opening a Coinbase exchange account, including an ID and tax ID check. That is the exchange, not the wallet, and is not part of the timed run. | Exchange app and wallet app are easy to mix up. |
| 2. Installation | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] |
| 3. Wallet creation | [TODO — HUMAN OBSERVATION REQUIRED] | Two wallets were created. Route offered first: e-mail login. Second route: recovery phrase, found under "More Options". | The recovery-phrase route is hidden under "More Options". With e-mail login it is unclear who holds the keys. |
| 4. Backup guidance | [TODO — HUMAN OBSERVATION REQUIRED] | E-mail login route: no backup guidance seen. Recovery-phrase route: backup was enforced, iCloud backup was pushed over writing the words down, it was confirmed with a password, and there was no word quiz. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 5. First receiving address | [TODO — HUMAN OBSERVATION REQUIRED] | Reached on the e-mail login route after about 3 minutes. The exact stopwatch reading is still open. Receive offers BTC, ETH and SOL. It does not offer XRP, XLM, DOGE or LTC. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 6. Finding the sending fee display | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] |
| 7. Finding the swap fee | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. A referral offer mentions a "10% discount on swap fees" and there is a Trader Status page. So swap fees exist, but no amount was visible. | No fee amount visible without a balance. |
| 8. Switching the interface to German | [TODO — HUMAN OBSERVATION REQUIRED] | German is only partly translated. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 9. Finding customer support | [TODO — HUMAN OBSERVATION REQUIRED] | Help only links out to help.coinbase.com. | [TODO — HUMAN OBSERVATION REQUIRED] |

## Fixed answers (these are scored)

| Question | Answer |
|---|---|
| Time from install tap to first receiving address | [TODO — HUMAN OBSERVATION REQUIRED] |
| Of that, time spent on the backup step | [TODO — HUMAN OBSERVATION REQUIRED] |
| Interruptions not caused by the wallet (left out of the time) | [TODO — HUMAN OBSERVATION REQUIRED] |
| How the new wallet was created | e-mail or social login |
| Backup guidance | none |
| Was a way to skip or postpone the backup offered? | [TODO — HUMAN OBSERVATION REQUIRED] |
| Did the wallet check the backup? | not applicable (no recovery phrase) |
| User interface | [TODO — HUMAN OBSERVATION REQUIRED] |
| Sending fee before confirming | [TODO — HUMAN OBSERVATION REQUIRED] |
| Changing the network fee | [TODO — HUMAN OBSERVATION REQUIRED] |
| Swap costs before confirming | blocked: empty wallet |
| German interface | partly |
| How the interface was switched to German | [TODO — HUMAN OBSERVATION REQUIRED] |
| Help or support inside the app | found with more steps or only a website |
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
| Backup options the wallet offered | [TODO — HUMAN OBSERVATION REQUIRED] |
| Backup option the wallet pushed | [TODO — HUMAN OBSERVATION REQUIRED] |
| Backup method used | [TODO — HUMAN OBSERVATION REQUIRED] |

## Second route (observation, not scored)

The score follows the route the wallet offers first. The tester also tried a second route.

| Question | Answer |
|---|---|
| How the second wallet was created | recovery phrase |
| Backup guidance | enforced |
| Backup options the wallet offered | both |
| Backup option the wallet pushed | encrypted cloud backup |
| Backup method used | [TODO — HUMAN OBSERVATION REQUIRED] |
| Did the wallet check the backup with a word quiz? | no |
| Note | A second wallet was created with a recovery phrase (under "More Options"). On that route the backup was enforced, the iCloud backup was pushed over writing the words down, it was confirmed with a password, and there was no word quiz. |

## Out of scope (not scored)

- Reference, not scored: before the wallet test, about 14 minutes went into opening a Coinbase exchange account in the Coinbase exchange app, including an ID and tax ID check. The exchange is a different product from the wallet. Nothing from it is scored; it is recorded only because a beginner can confuse the two.

## Overall impression

- User interface: [TODO — HUMAN OBSERVATION REQUIRED]
- What worked well: [TODO — HUMAN OBSERVATION REQUIRED]
- What a beginner would struggle with: Exchange and wallet are easy to confuse: the tester first opened a Coinbase exchange account with an ID and tax ID check (about 14 minutes) before reaching the wallet. The store name "Trade to Win" does not say wallet first. The recovery phrase is hidden under "More Options". With e-mail login it is unclear who holds the keys. The app is strongly focused on trading: perpetuals with up to 40x, predictions, meme coins. German is only partly translated. Help only links out to help.coinbase.com.
- Problems and interruptions: About 14 minutes spent on the Coinbase exchange account before the wallet test. Not part of the timed run.
- What you could not test, and why: Swap fee amount: blocked by the empty wallet. Fees exist (referral offer of a "10% discount on swap fees", Trader Status page), but no amount was visible.
