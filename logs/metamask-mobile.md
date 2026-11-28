# Hands-on test log: MetaMask, mobile app

**Never write seed words, keys, PINs or full addresses here.**

One log per wallet and platform, in the format of LIGHT UP's hands-on test log. It contains only what the tester saw. This file is generated from its twin `.json` file by `python tools/render_logs.py`.

Software Wallets (Track 2) · MetaMask · 2026-11-28 · iPhone 12, iOS 27.2.1 · mobile app

| Field | Entry |
|---|---|
| Tester | mobile tester |
| App or extension version | 8.21.0 |
| Exact product name in the store | MetaMask (as written by the tester; version read in the menu under About MetaMask) |
| Order of testing today (1st, 2nd, 3rd) | 3 |
| Start and end time of the whole test | exact start not noted; the timed new wallet started at about 15:25 to about 15:30 |
| Total minutes for this wallet | 5 |

How this log was entered: From the tester's full log. Scoring follows the route the wallet offers first, which here is the social login. The tester timed the other route (recovery phrase), so setup time, backup guidance and backup check of the scored route are left open (NOT VERIFIED), and the recovery-phrase route is recorded below as an observation without points.

## Steps

| Step | Time (minutes) | Observation | Where you got stuck |
|---|---|---|---|
| 1. Download | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | Nowhere. |
| 2. Installation | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] | Nowhere. |
| 3. Wallet creation | [TODO — HUMAN OBSERVATION REQUIRED] | Clear start: "Create a new wallet" or "I have an existing wallet". After "Create a new wallet": Continue with Google, Apple or Telegram as three large white buttons, then "or", then a grey button "Use Secret Recovery Phrase". Two wallets were created: a first account earlier, then, after locking the app, a new wallet with a recovery phrase. The second one was timed. | Nowhere. |
| 4. Backup guidance | [TODO — HUMAN OBSERVATION REQUIRED] | Recovery-phrase route: the recovery phrase screen appears during setup, with the words hidden until "Tap to reveal", a warning that no one should watch the screen and an explanation "What is a Secret Recovery Phrase?". "Remind me later" allows postponing. The 12 words were written down. Check: a quiz with 3 empty slots and 3 words to put in the right order; on a mistake it resets and the words are shuffled again. With the social login, the recovery phrase can be viewed later in the app. | Nowhere. |
| 5. First receiving address | [TODO — HUMAN OBSERVATION REQUIRED] | Recovery-phrase route: about 5 minutes from clock times of about 15:25 to about 15:30, no stopwatch, including writing down the words and the quiz. Account 1, Addresses, each with copy and QR code: Ethereum, Bitcoin Native SegWit, Solana, Tron, Stellar, Linea, Arbitrum, Arc, BNB Chain, Base, Monad, OP, Polygon. All EVM networks share one address. Not offered: XRP, DOGE, LTC. | Nowhere. |
| 6. Finding the sending fee display | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. The network fee could not be seen either. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 7. Finding the swap fee | [TODO — HUMAN OBSERVATION REQUIRED] | Blocked: empty wallet. Swap is available through the "+" button. | [TODO — HUMAN OBSERVATION REQUIRED] |
| 8. Switching the interface to German | [TODO — HUMAN OBSERVATION REQUIRED] | Full German. Switched in the app: menu, Settings, "Preferences and display", language, Deutsch. Many base currencies can be selected; prices are in US$ by default. | Nowhere. |
| 9. Finding customer support | [TODO — HUMAN OBSERVATION REQUIRED] | 2 taps: menu, "Contact support". Also at the bottom of Home and in the Money "More" menu. It opens the external help website. Support channels seen in the app: the help centre link. No in-app chat, bot, ticket or e-mail form seen. | Nowhere. |

## Fixed answers (these are scored)

| Question | Answer |
|---|---|
| Time from install tap to first receiving address | [TODO — HUMAN OBSERVATION REQUIRED] |
| Of that, time spent on the backup step | [TODO — HUMAN OBSERVATION REQUIRED] |
| Interruptions not caused by the wallet (left out of the time) | none |
| How the new wallet was created | [TODO — HUMAN OBSERVATION REQUIRED] |
| Backup guidance | [TODO — HUMAN OBSERVATION REQUIRED] |
| Was a way to skip or postpone the backup offered? | [TODO — HUMAN OBSERVATION REQUIRED] |
| Did the wallet check the backup? | [TODO — HUMAN OBSERVATION REQUIRED] |
| User interface | clear |
| Sending fee before confirming | blocked: empty wallet |
| Changing the network fee | blocked: empty wallet |
| Swap costs before confirming | blocked: empty wallet |
| German interface | full |
| How the interface was switched to German | In the app: menu, Settings, Preferences and display, language, Deutsch. |
| Help or support inside the app | found with more steps or only a website |
| Number of taps or clicks to reach help | 2 |

## Coins offered under "Receive"

An observation. It comes before what the provider's website says.

| Coin | Offered under Receive? |
|---|---|
| Bitcoin (BTC) | yes |
| Ethereum (ETH) | yes |
| Solana (SOL) | yes |
| XRP | no |
| Stellar (XLM) | yes |
| Dogecoin (DOGE) | no |
| Litecoin (LTC) | no |

## Extra notes (not scored)

| Question | Answer |
|---|---|
| Backup options the wallet offered | other |
| Backup option the wallet pushed | other |
| Backup method used | manual words |

## Second route (observation, not scored)

The score follows the route the wallet offers first. The tester also tried a second route.

| Question | Answer |
|---|---|
| How the second wallet was created | recovery phrase |
| Backup guidance | prompted |
| Backup options the wallet offered | manual words |
| Backup option the wallet pushed | [TODO — HUMAN OBSERVATION REQUIRED] |
| Backup method used | manual words |
| Did the wallet check the backup with a word quiz? | yes |
| Note | The tester timed the recovery-phrase route: "Create a new wallet", then "Use Secret Recovery Phrase". About 5 minutes from clock times of about 15:25 to about 15:30, no stopwatch, including writing down the 12 words and the quiz. It was the second wallet created in the app, so the time does not start at the install tap. Backup: prompted, the phrase screen appears during setup; "Remind me later" allows postponing. Backup check: yes, a word-order quiz that resets and reshuffles on a mistake. |

## Other observations (not scored)

- Backup options offered: the 12 words written down by hand, or a social login (Google, Apple, Telegram) where the recovery phrase can be viewed later in the app.
- The option the wallet pushed was the social login: three large white buttons. "Use Secret Recovery Phrase" is a grey button below "or".
- On the recovery-phrase route the backup can be postponed with "Remind me later".
- The Addresses page is long, and the same address appears for 9 networks. The token list shows "Ethereum" several times, once per network.
- The app contains trading and prediction features: a 5-minute BTC "Up or Down" prediction, perpetuals, RWAs and sports. Home shows "Fund your wallet", top traders with "Follow" and meme coins. The setup survey lists perpetuals and prediction markets next to sending and receiving.
- A "Money" account shows yield offers (up to 5.7% APY in mUSD, "Earn 12% APR"), a card and a rewards opt-in for partner campaigns.
- Prices are shown in US$ by default. Other base currencies can be selected.
- German is full on the mobile app and was switched in the app. The tester of the Chrome extension of the same wallet did not find a language option.

## Overall impression

- User interface: clear
- What worked well: Clear start: "Create a new wallet" or "I have an existing wallet". The 12-word recovery phrase is hidden until you tap to reveal, with a warning that no one should watch your screen and a "What is a Secret Recovery Phrase?" explanation. The backup is checked with a word-order quiz that resets and reshuffles on a mistake. Setup takes about 5 minutes. The interface can be switched fully to German in the app, and many base currencies can be chosen. Besides BTC, ETH and SOL it also offers Stellar (XLM), Tron and many EVM networks, all on one Addresses page with copy and QR buttons. "Contact support" is easy to find in several places. Settings are well structured.
- What a beginner would struggle with: The app pushes social login over the recovery phrase, and with social login the phrase is only visible later, so it is easy never to write it down. Even on the recovery-phrase route the backup can be postponed with "Remind me later". If the quiz is wrong it resets and reshuffles, which can be frustrating. The Addresses page is long, and the same address appears for 9 networks. The app shows a lot beyond a simple wallet: trading, predictions, yield offers and rewards. Prices default to US$, not euros. Contact support only links out to the website.
- Problems and interruptions: None. The tester got stuck nowhere.
- What you could not test, and why: Sending fee, network fee and swap costs, because the wallet was empty.
