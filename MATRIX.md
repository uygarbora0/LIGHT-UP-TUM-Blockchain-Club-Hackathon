# Software wallet matrix: usability, networks, fees and support

**Version:** 1.0-pilot · **Fixed on:** 2026-11-28, before any wallet was tested or researched · **Team:** ClaudesPlan · **Track 2, Focus B**

This matrix rates how easy a software wallet is to start with, what it supports, how clearly it shows costs and how you get help. It gives up to 100 points.

**It is not a security rating.** Security is a separate topic (Focus A) and carries no points here. A higher score means a wallet did better on the criteria below. It does not mean the wallet is safer or better for everyone.

## 1. How the pilot is set up

- Three wallets, each tested on two platforms: the mobile app (iPhone) and the Chrome browser extension. (See change log 15:40 and 16:20: Coinbase Wallet was first looked at as the web app. Its Chrome extension was tested afterwards and is the scorecard.)
- One tester does all mobile tests. One tester does all extension tests. So inside one platform, the same person on the same device tested all three wallets.
- Each wallet gets **one scorecard per platform**: six scorecards in total. Mobile and extension are never merged into one number. They are shown side by side.
- Public facts are collected once per wallet. If an official source says a fact differs by platform, it is recorded per platform.
- Each tester notes the order in which they tested the wallets, because the third setup is usually faster than the first.

## 2. Points overview

| Category | ID | Criterion | Max. |
|---|---|---|---:|
| Usability | U1 | Time from download to first receiving address | 10 |
| Usability | U2 | Backup guidance | 7 |
| Usability | U3 | Backup verification | 3 |
| Usability | U4 | User interface clarity | 5 |
| Usability | U5 | German language | 5 |
| Usability | U6 | Platforms | 5 |
| Networks and coins | N1 | Natively supported networks | 10 |
| Networks and coins | N2 | Coverage of the top 20 assets | 10 |
| Fees | F1 | Sending fee shown before you confirm | 10 |
| Fees | F2 | Swap fee transparency | 10 |
| Fees | F3 | Adjustable network fee | 5 |
| Support | S1 | Support channels | 5 |
| Support | S2 | Support in German | 5 |
| Support | S3 | Documentation | 5 |
| Support | S4 | Help reachable from inside the app | 5 |
| **Total** | | | **100** |

Category totals: Usability 35 · Networks and coins 20 · Fees 25 · Support 20.

## 3. Evidence rules

Every data point has exactly one evidence type:

| Type | Meaning |
|---|---|
| OBSERVATION | A tester saw it and wrote it in a hands-on log. |
| PUBLIC FACT | An official source states it. Stored with URL and access date in `data/public_facts.csv`. |
| ESTIMATE | Calculated or approximated, with the assumptions written down. Estimates never earn points, with one exception under U1 (see change log, 15:25). |
| NOT VERIFIED | We could not establish it. |

Every result has exactly one of these outcomes:

| Outcome | Meaning | Effect on the score |
|---|---|---|
| Scored | Verified, and the wallet earns the points of its band. | Counts. |
| FEATURE ABSENT | We verified that the feature does not exist. | 0 points. Counts. |
| NOT APPLICABLE | The criterion cannot apply to this wallet. | Removed from the maximum. |
| NOT VERIFIED | We do not know. | Earns nothing, is never treated as "absent", and lowers evidence coverage. |

Missing information is never proof that a feature is absent. "Absent" needs a source or an observation that says so.

**Which evidence counts.** Each criterion below names its evidence. Where both are allowed, an OBSERVATION comes first. A PUBLIC FACT from the wallet's own documentation is used only when the tester could not reach the screen, for example because an empty wallet cannot open the fee screen. The scorecard shows which type was used. If an observation and a public fact disagree, the observation scores and the disagreement is listed.

**Official sources only.** The wallet's own website, help centre, fee page, app store listing and code repository. Comparison websites are not used as evidence.

## 4. Criteria and scoring

### Usability · 35 points

**U1 · Time from download to first receiving address · 10**

- Start: the tester taps or clicks the install button in the official store ("Get" in the App Store, "Add to Chrome" in the Chrome Web Store).
- Stop: a receiving address or its QR code is visible on screen for any network.
- The tester creates a **new** wallet on the path the wallet offers first. The path is recorded (recovery phrase, passkey, e-mail or social login, other).
- The backup step is part of the measured time. Its duration is also noted separately, so a careful backup is visible and not just "slow".
- Interruptions that have nothing to do with the wallet are noted and left out of the time.

| Time | Points |
|---|---:|
| up to 3:00 | 10 |
| 3:01 to 5:00 | 8 |
| 5:01 to 8:00 | 6 |
| 8:01 to 12:00 | 4 |
| 12:01 to 20:00 | 2 |
| over 20:00 | 0 |

Evidence: OBSERVATION only. No time recorded: NOT VERIFIED.
Exception (change log, 15:25): if a tester had no stopwatch and only noted clock times, the time is shown as an ESTIMATE and scored at the slowest time the clock times allow (end minus start, plus one minute).
Limit: one timed run per wallet and platform. Times are comparable only inside the same platform, because each platform had a different tester and device.

**U2 · Backup guidance · 7**

How strongly does the wallet make you secure your recovery method before you can receive money?

| Result | Meaning | Points |
|---|---|---:|
| Enforced | The tester could not reach the receiving address without completing the backup or recovery step. | 7 |
| Prompted | A full screen asked for the backup, but the tester could postpone it ("later", "skip for now"). | 4 |
| Skippable | Backup was only an optional link or a setting. No screen stopped the tester. | 2 |
| None | The tester saw no backup guidance before the receiving address. | 0 |

Evidence: OBSERVATION only. Not recorded: NOT VERIFIED.

**U3 · Backup verification · 3**

Does the wallet check that you really saved your recovery phrase, for example by asking for some of the words again?

| Result | Points |
|---|---:|
| Yes, the wallet checks | 3 |
| No check | 0 |
| The wallet uses no recovery phrase on the tested path (passkey, e-mail login) | NOT APPLICABLE |

Evidence: OBSERVATION only. The tester completes the backup to see this step. Recovery words are never written into a log.

**Note, not scored: where the backup is stored.** Some wallets offer an encrypted cloud backup, for example in iCloud with a password, next to or instead of writing down the recovery words. A cloud backup is easier for a beginner. It also moves the recovery secret into the cloud, where it depends on the cloud account and the password. Whether that is a good trade belongs in a future security section. Here it earns and costs no points. The testers note which backup options a wallet offered, which one it pushed and which one they used, and the results show these notes.

**U4 · User interface clarity · 5**

The tester's overall judgement, on the scale of LIGHT UP's hands-on log.

| Result | Hardware matrix wording | Points |
|---|---|---:|
| Clear | Good | 5 |
| Acceptable | Medium | 2.5 |
| Not clear | Poor | 0 |

Evidence: OBSERVATION only.

**U5 · German language · 5**

| Result | Points |
|---|---:|
| The whole interface is available in German on this platform | 5 |
| Partly German: some screens stay in English | 2.5 |
| Not available in German | 0 |

Evidence: OBSERVATION first. Fallback: PUBLIC FACT (official language list or store listing).
If a tester looked for a language option and could not find it, that is recorded as "not found by the tester". It is not scored as "not available". The public fact scores, and the gap between "it exists" and "a beginner can find it" is listed in the results (change log, 15:25).

**U6 · Platforms · 5**

One point for each: iOS app · Android app · Chrome extension · extension for at least one more browser (Firefox, Safari or Edge store) · standalone desktop program.

Evidence: PUBLIC FACT (official store listing or official download page). Same for both scorecards of a wallet. Each of the five items is verified separately.

### Networks and coins · 20 points

**N1 · Natively supported networks · 10**

Count the distinct blockchain networks the wallet supports out of the box on the scored platform.

- A network counts if the wallet's official documentation or the app itself lists it as built in.
- It does not count if you must type in network details yourself, install a plug-in, or connect another wallet or app.
- Each network counts once. Test networks do not count. Tokens are not networks.

| Networks | Points |
|---|---:|
| 1 | 1.25 |
| 2 | 2.5 |
| 3 | 3.75 |
| 4 | 5 |
| 5 | 6.25 |
| 6 to 10 | 7.5 |
| 11 to 50 | 8.75 |
| more than 50 | 10 |

These are the bands of the hardware wallet matrix, scaled from 8 to 10 points.
Evidence: PUBLIC FACT (official supported-networks page). No official list found: NOT VERIFIED. For Bitcoin, Ethereum, Solana, XRP Ledger, Stellar, Dogecoin and Litecoin, the tester also looks under "Receive". That OBSERVATION comes first: a network the tester found is counted even if the public list does not name it, and a network the tester did not find is not counted. Each such correction is listed in the results.

**N2 · Coverage of the top 20 assets · 10**

- The asset list is fixed: the top 20 by market capitalisation on CoinGecko, taken once on 2026-11-28 and saved in `data/asset_universe.csv`. Stablecoins are included.
- Each asset is counted on its own network (column `counted_networks`). Wrapped tokens count only on their home network. An asset issued on several networks counts if the wallet supports at least one of them.
- An asset is **covered** if the wallet natively supports that network (rule N1) and can hold tokens on it.
- 0.5 points per covered asset. Support only through a plug-in or another app is listed but earns nothing.
- Each asset is verified separately. An asset we could not verify earns nothing and lowers evidence coverage by its 0.5 points.

Evidence: PUBLIC FACT. For BTC, ETH, SOL, XRP, XLM and DOGE, what the tester saw under "Receive" comes first and is recorded as an OBSERVATION.

### Fees · 25 points

Four kinds of cost are kept apart: the **network fee** (goes to the network, not the wallet), the **wallet fee** (kept by the wallet provider), the **spread** (a worse exchange rate than the market) and **third-party provider fees** (charged by the service that carries out a swap).

**F1 · Sending fee shown before you confirm · 10**

| Result | Points |
|---|---:|
| The network fee is shown as an amount on the screen where you confirm | 10 |
| The fee is only visible after opening a details view | 5 |
| No fee is shown before confirming | 0 |

Evidence: OBSERVATION first. If the tester notes "blocked: empty wallet", fallback is a PUBLIC FACT: official documentation that shows or describes the confirmation screen. Neither: NOT VERIFIED.

**F2 · Swap fee transparency · 10**

Part a · Published wallet fee · 4 points · PUBLIC FACT (official fee page or help article)

| Result | Points |
|---|---:|
| An exact rate is published, or the provider states that it charges no swap fee | 4 |
| Only a range or "up to" figure is published | 2 |
| A fee is charged but no rate is published | 0 |
| Nothing found either way | NOT VERIFIED |

Part b · Fee display in the swap quote · 6 points · OBSERVATION first, same fallback as F1

| Result | Points |
|---|---:|
| The quote lists the wallet fee separately from network or provider costs | 6 |
| Only a total, or only the amount you receive | 3 |
| No cost information before confirming | 0 |

A wallet with no swap function on the scored platform: F2 is NOT APPLICABLE. A fee we could not find is never recorded as a zero fee.

**F3 · Adjustable network fee · 5**

| Result | Points |
|---|---:|
| You can enter your own fee value | 5 |
| You can only choose between presets (for example slow, normal, fast) | 3 |
| The fee cannot be changed | 0 |

Rated on any natively supported network where fees can vary. Evidence: OBSERVATION first, same fallback as F1.

### Support · 20 points

**S1 · Support channels · 5**

E-mail or ticket form: 2 · chat: 2 · phone: 1. Forums and social media are listed but earn nothing. Whether the chat is a person or a bot is noted.
Evidence: PUBLIC FACT (official support page). Each channel is verified separately.

**S2 · Support in German · 5**

| Result | Points |
|---|---:|
| An official source says you can get support in German | 5 |
| Help-centre articles exist in German, but no German contact is stated | 2.5 |
| An official list of support languages exists and German is not on it | 0 (FEATURE ABSENT) |
| No statement found | NOT VERIFIED |

Evidence: PUBLIC FACT.

**S3 · Documentation · 5**

The official help centre has an article on: creating a wallet (2) · backup and recovery (2) · fees (1).
Evidence: PUBLIC FACT, one URL per article.

**S4 · Help reachable from inside the app · 5**

| Result | Points |
|---|---:|
| Help or support found in 3 taps or clicks or fewer from the main screen | 5 |
| Found, but it takes more steps or only opens a general website | 3 |
| Not found within 2 minutes of looking | 0 |

Evidence: OBSERVATION only. "Not found" is recorded as "not found by the tester", not as "does not exist".

**Proposed for a later round, not scored today: support response time.** Send the same beginner question to each provider, then record the time to the first human answer, its language and whether it solved the question (good / medium / poor, as in the hardware matrix). A ticket sent today would not be answered before the deadline.

## 5. How the score is calculated

For each scorecard:

- **Applicable maximum** = 100 minus the points of NOT APPLICABLE items.
- **Verified maximum** = applicable maximum minus the points of NOT VERIFIED items.
- **Raw score** = points earned. Unverified items earn nothing, so this is the lowest the score can be. Shown as "points out of applicable maximum", and as a rating out of 10 in LIGHT UP's format (points ÷ 10; with a maximum of 97, points ÷ 9.7).
- **Evidence coverage** = verified maximum ÷ applicable maximum, in percent.
- **Coverage-adjusted score** = points earned ÷ verified maximum × 100.

Both scores are always shown together with evidence coverage. The adjusted score answers "how well did the wallet do on what we could check?". It can flatter a wallet with little evidence, because unchecked criteria simply disappear from it. If evidence coverage is below 60%, the adjusted score is marked as not reliable.

`score.py` calculates everything from the structured logs and `data/public_facts.csv`. No score is typed in by hand.

## 6. From the hardware wallet matrix to this one

Source: LIGHT UP hardware wallet matrix (`brief/matrices/hardware-wallet.md`). "Scored here" says whether this Focus B matrix gives points for it.

| Hardware-wallet criterion | Software-wallet decision | Reason | Scored here |
|---|---|---|---|
| Registered office (8) | KEEP | A company fact that applies to any provider. | No, security topic |
| Year founded (12) | KEEP | Same: track record of the provider. | No, security topic |
| Data retention (4) | ADAPT | Apps can also collect usage and connection data, so the privacy policy needs a wider look. | No, security topic |
| Trustpilot (6) | ADAPT | App store ratings have far more reviews for apps. | No, security topic |
| Open source, software and hardware (12) | ADAPT | Only the software half applies. Collected here as an unscored fact. | No, shown as information |
| Secure element chip (5) | DROP | There is no device. | No |
| Two-factor authentication (2) | ADAPT | Becomes app lock: PIN, password or biometrics. | No, security topic |
| Multi-signature (2) | KEEP | Exists for software wallets too. | No, security topic |
| Passphrase (2) | ADAPT | Becomes recovery options: phrase, passkey, cloud or login. | Partly: U2 and U3 rate the guidance |
| Authenticity check (2) | ADAPT | Becomes: is the app in the official store under the verified publisher? | No, security topic |
| All security-relevant input on the device (4) | DROP | There is no separate device. | No |
| Quantum-ready (1) | KEEP | Applies to the keys, not the device. | No, security topic |
| Number of natively supported blockchains (8) | KEEP | Same counting rule and bands, scaled to 10 points. | N1 |
| Coverage of top 100 assets (8) | ADAPT | Top 20, snapshot of today, 0.5 points per asset. Small enough to verify with a source for each asset. | N2 |
| User interface (2) | ADAPT | Same three steps, more points, plus two measured criteria: setup time and backup guidance. | U1 to U4 |
| App and desktop version (2) | ADAPT | Five platform types, because software wallets also live in the browser. | U6 |
| German language (2) | KEEP | Matters to LIGHT UP's readers. Rated per platform. | U5 |
| Touchscreen (1) | DROP | Describes a device. | No |
| Connection options (1) | DROP | Cable and wireless describe a device. | No |
| Support response time, quality, language (6) | ADAPT | Split into four checks that can be done in one day. Response time is proposed for a later round. | S1 to S4 |
| Purchase price (4) | ADAPT | Software wallets are free to install. The cost is in the fees, so price becomes fee transparency. | F1 to F3 |
| NFT support (2) | DROP | Not part of a beginner's first steps. Can be shown as information. | No |
| Staking (2) | DROP | Same, and it is close to a product recommendation. | No |
| Screen size, build quality, weight (2) | DROP | Describes a device. | No |

Weights side by side:

| Category | Hardware matrix | This matrix |
|---|---:|---:|
| Security | 60 | 0 (separate topic) |
| Asset support / networks and coins | 16 | 20 |
| Usability | 8 | 35 |
| Customer support | 6 | 20 |
| Price / fees | 4 | 25 |
| Features | 4 | 0 |
| Design | 2 | 0 |

The weights are a proposal for a pilot. At LIGHT UP, weights go to a community poll before they change a matrix.

## 7. Safety rules for testing

- New, empty wallets only. No real money, no real transactions.
- Recovery words, private keys, PINs, passwords and full addresses are never written into a log, a chat, a shared document or a prompt. The log form has no fields for them.
- No tester is asked for a screenshot or a recovery phrase, not even to check a step.
- Logs name the device model and system version, never a serial number or other device identifier.
- Before every push, `python tools/prepush_check.py` scans the logs, data, results and pitch files for recovery-phrase-like word runs, wallet addresses and e-mail addresses. A match stops the push until a person has looked at it.

## 8. Change log

Scoring rules and points are not changed after wallet results are known. Any later correction is listed here with time and reason.

| Date and time (CET) | Change | Reason |
|---|---|---|
| 2026-11-28 13:44 | Version 1.0-pilot fixed. | First version. |
| 2026-11-28 13:55 | Clarification for N2, no change to points: for the asset HYPE, the network "Hyperliquid" includes HyperEVM. Applied to all three wallets. | The public sources name HyperEVM, not "Hyperliquid". Made after the public facts were collected and before any hands-on result was known. |
| 2026-11-28 16:30 | Presentation only: the overview tables also show the raw score as a rating out of 10, LIGHT UP's format (points ÷ 10; with a maximum of 97, points ÷ 9.7). No change to rules or points. | LIGHT UP shows ratings as points ÷ 10. |
| 2026-11-28 16:20 | The Coinbase Wallet Chrome extension was tested after all. Its log replaces the web-app scorecard of 15:40, so all three wallets are again scored on the mobile app and the Chrome extension. The web-app notes are kept as an unscored reference. No change to rules or points. | The log arrived late. For this extension the setup time was not measured and stays NOT VERIFIED. |
| 2026-11-28 16:10 | Rule added for U5, no change to points: if a tester reports that German is available but does not say whether every screen is German, it is scored as "partly" (2.5), the lower of the two possible results. | One log said "available" without the extent. Decided after that log arrived; the lower result cannot flatter the wallet. |
| 2026-11-28 16:05 | Route rule applied to MetaMask on the iPhone, no change to rules or points: the route offered first is the social login (Google, Apple, Telegram as three large buttons; the recovery phrase is a grey button below "or"). The tester timed the recovery-phrase route. So U1, U2 and U3 of this scorecard are NOT VERIFIED, and the recovery-phrase route (prompted backup, "Remind me later" possible, word-order quiz, about 5 minutes) is shown as an OBSERVATION without points. This is the same rule as for Coinbase Wallet and Phantom on the iPhone. Open point: the log for the MetaMask Chrome extension does not say whether a social login was offered there first; that scorecard is scored on the route its tester ran. | Applied as written, although it leaves 20 points of this scorecard unverified. |
| 2026-11-28 15:40 | Deviation from the pilot set-up in section 1, no change to rules or points: Coinbase Wallet was tested in the desktop browser as the web app, not as the Chrome extension. Its second scorecard is labelled "desktop browser (web app)". The Chrome extension exists in the Chrome Web Store but was not tested. Public facts that were collected for the extension only are not used for the web app. | The tester used the web app. Reported as it happened. |
| 2026-11-28 15:25 | Exception for U1, no change to points or bands: a setup time known only from clock times (no stopwatch) is labelled ESTIMATE and scored at the slowest time the clock times allow. | One tester noted 14:50 to 15:00 without a stopwatch. Decided by the team after that log arrived. Scoring the slowest possible time (11:00) cannot flatter the wallet, and here the whole range falls into one band. |
| 2026-11-28 15:25 | Rule added for U5, no change to points: "not found by the tester" is recorded but not scored as "not available". The public fact scores and the gap is listed as a finding. Receive-list wording: a coin the tester did not see is shown as "not seen under Receive" (0 points for that asset), not as FEATURE ABSENT. | One tester could not find a language option although the official code repository ships a German translation. Decided after that log arrived. |
| 2026-11-28 14:25 | Clarification for U1 to U3, no change to points: when a tester creates wallets on more than one route, U1, U2 and U3 are all scored on the route the wallet offers first, as U1 already said. A second route is recorded in the log and shown in the results as an OBSERVATION without points. | One tester created two wallets (e-mail login first, recovery phrase second). The rule was applied as written. It lowers that scorecard's backup score, because the first route showed no backup guidance. |
| 2026-11-28 14:15 | Evidence rule for N1 and N2 extended, no change to points: the tester's "Receive" list (seven coins) is an OBSERVATION and comes before the public network list. | Follows the general rule in section 3 that an observation comes before a public fact. Asked for by the team while the hands-on tests were still running, before any hands-on result reached the scoring. |
| 2026-11-28 14:15 | Unscored note on encrypted cloud backup added under U3. Three optional, unscored fields added to the log form (backup options offered, option pushed, method used). | The testers met cloud backups. The topic belongs to security and gets no points here. |
| 2026-11-28 13:55 | Clarification for U5, no change to points: the language list in an app store is not treated as a complete list. "English only" in a store listing is NOT VERIFIED, not FEATURE ABSENT. Applied to all three wallets. | For one wallet the store listed English only while its official code repository ships a German translation. Made before any hands-on result was known. |
