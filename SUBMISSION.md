# Comparison team submission

**Team name:** ClaudesPlan (Luka, Fırat, Uygar) · **Track:** Software Wallets (Track 2) · **Chosen topic:** Focus B, usability, features and pilot · **Test date:** 2026-11-28 · **Matrix version:** software wallet matrix 1.0-pilot ([MATRIX.md](MATRIX.md)), built from the LIGHT UP hardware wallet matrix in [brief/matrices/hardware-wallet.md](brief/matrices/hardware-wallet.md) · **Category and criteria you worked on:** usability (U1 to U6), networks and coins (N1, N2), fees for sending and swapping (F1 to F3), support (S1 to S4) · **AI tools used:** Claude Code, for collecting public facts, writing the scoring script and editing. All hands-on tests were done by people.

**In one paragraph.** LIGHT UP has no software wallet comparison yet. We wrote a 100-point matrix for the part a beginner meets first: getting started, what the wallet supports, how clearly it shows costs, and where to get help. We tried it on Coinbase Wallet, MetaMask and Phantom, each on the iPhone app and in the desktop browser. That gives six scorecards. In the browser, MetaMask and Phantom were tested as Chrome extensions. Coinbase Wallet was tested as its web app; its Chrome extension exists but was not tested. Every rating is marked as a tester's observation or a public fact with source and date, and a small script calculates the scores, so no number is typed in by hand. This is not a security rating and not a recommendation.

**Scope.** Of the four items under "What to submit" in the track brief, items 2 and 3 apply to Focus B and are answered here. Item 1 (scope, inclusion rules and provider list, Focus C) and item 4 (explanation texts tested on a peer, Focus A) were not part of our topic and were not done. The three wallets were chosen by the team for the pilot. They are not the result of inclusion rules.

## Proposed change

The full list, with a decision for each of the 24 hardware-wallet criteria (keep, adapt or drop), is in [MATRIX.md, section 6](MATRIX.md#6-from-the-hardware-wallet-matrix-to-this-one).

| Current criterion, points or presentation | Proposed change | Why it helps the reader |
|---|---|---|
| No software wallet comparison. The hardware matrix gives 60 of 100 points to security, and several of its criteria need a device. | A separate 100-point matrix for software wallets: usability 35, networks and coins 20, fees 25, support 20. Security stays its own topic and gets no points here. | Beginners often start with an app. They can compare what they will actually meet in the first hour, without a security score that is built for devices. |
| User interface: good, medium or poor, 2 points. | Keep the three-step judgement (5 points) and add two things that can be measured: time from download to the first receiving address (10 points, fixed time bands) and backup guidance (7 points) plus backup check (3 points). | "Easy to use" becomes something a reader can check: how long it took, and whether the wallet made the tester save a recovery method before receiving money. |
| App and desktop version: both 2 points, one 1 point. | Five platform types, 1 point each. Every wallet gets one scorecard per platform, shown side by side and never merged. | The same wallet can behave differently on the phone and in the browser. Readers see the version they will use. |
| Asset quality: coverage of the top 100 assets. | Coverage of a fixed top 20 list, 0.5 points per asset, each with a source. The network count keeps LIGHT UP's bands. | Small enough that every "yes" and "no" has a source a reader can open. |
| Purchase price, 4 points. | Fee transparency, 25 points: is the sending fee shown before you confirm, is the wallet's swap fee published and shown, can you change the network fee. | Software wallets cost nothing to install. The cost sits in fees, and beginners often do not see it until afterwards. |
| Support: response time, quality and language in one rating, 6 points. | Four checks that fit in one day: channels, German support, documentation, and whether help can be reached from inside the app (20 points). Response time is proposed for a later round. | Readers learn where help is before they need it. |
| One rating per product. | Three numbers per scorecard: raw score, evidence coverage, and coverage-adjusted score. Every result is labelled observation, public fact or not verified. | Readers see how much of a rating was actually checked, and nothing unknown is quietly counted as "missing feature". |
| Secure element, touchscreen, connection options, design, NFT support, staking. | Dropped from this matrix. | They describe a device, or they are not part of a beginner's first steps. |

## Test observations

**How we record "feature absent", "not applicable" and "not verified":**

| We write | When | Effect on the score |
|---|---|---|
| FEATURE ABSENT | A tester saw that it is missing, or an official source shows the limit, for example a complete list of supported networks without that network. | 0 points for that item. |
| NOT APPLICABLE | The criterion cannot apply, for example "does the wallet check your recovery phrase" when the wallet uses no recovery phrase. | The item is taken out of the maximum. |
| NOT VERIFIED | We do not know: the tester could not reach the screen and no official source settles it. | No points, never counted as absent, and it lowers evidence coverage. |

Every data point also carries one evidence type: OBSERVATION (a tester saw it, in [logs/](logs/)), PUBLIC FACT (an official page, in [data/public_facts.csv](data/public_facts.csv) with URL and date), ESTIMATE (calculated, never scored) or NOT VERIFIED.

**Observations and sources.** This table is filled in by `score.py` from the logs and the public facts.

<!-- score.py:observations:start -->
| Product and version | Evidence and date | Observation | Result | Limitation |
|---|---|---|---|---|
| Coinbase Wallet, mobile app, version 30.22.4 | Hands-on log [logs/coinbase-wallet-mobile.md](logs/coinbase-wallet-mobile.md), 2026-11-28 | first receiving address after time not recorded; backup: none; backup checked: not applicable; interface: not recorded; sending fee: not recorded; swap costs: blocked empty wallet; German: partly; help: found more or website | Raw 48.75 of 97 · adjusted 66.8 · coverage 75% | 5 items not verified (24 points). One timed run, one tester. |
| Coinbase Wallet, desktop browser (web app), version web app in the browser, no version number | Hands-on log [logs/coinbase-wallet-webapp.md](logs/coinbase-wallet-webapp.md), 2026-11-28 | first receiving address after time not recorded; backup: not recorded; backup checked: not recorded; interface: acceptable; sending fee: blocked empty wallet; swap costs: blocked empty wallet; German: not found by tester; help: found more or website | Raw 33.25 of 100 · adjusted 71.5 (not reliable: low coverage) · coverage 46% | 18 items not verified (53.5 points). One timed run, one tester. |
| Coinbase Wallet, public facts | 47 facts from 14 official pages, opened 2026-11-28 ([data/public_facts.csv](data/public_facts.csv)) | mobile app: 12 built-in networks, 10 of 20 top assets covered; desktop browser (web app): 11 built-in networks, 9 of 20 top assets covered | Feeds criteria U5, U6, N1, N2, F1 to F3, S1 to S3 | 17 facts could not be verified |
| MetaMask, mobile app, version 8.21.0 | Hands-on log [logs/metamask-mobile.md](logs/metamask-mobile.md), 2026-11-28 | first receiving address after time not recorded; backup: not recorded; backup checked: not recorded; interface: clear; sending fee: blocked empty wallet; swap costs: blocked empty wallet; German: full; help: found more or website | Raw 62.75 of 100 · adjusted 87.8 · coverage 72% | 9 items not verified (28.5 points). One timed run, one tester. |
| MetaMask, Chrome extension, version not recorded | Hands-on log [logs/metamask-extension.md](logs/metamask-extension.md), 2026-11-28 | first receiving address after about 10 min (clock times 14:50 to 15:00, no stopwatch) (estimate); backup: enforced; backup checked: yes; interface: clear; sending fee: not recorded; swap costs: not recorded; German: not found by tester; help: found more or website | Raw 74.25 of 100 · adjusted 81.1 · coverage 92% | 6 items not verified (8.5 points). One timed run, one tester. |
| MetaMask, public facts | 53 facts from 18 official pages, opened 2026-11-28 ([data/public_facts.csv](data/public_facts.csv)) | mobile app: 20 built-in networks, 13 of 20 top assets covered; Chrome extension: 20 built-in networks, 13 of 20 top assets covered | Feeds criteria U5, U6, N1, N2, F1 to F3, S1 to S3 | 7 facts could not be verified |
| Phantom, mobile app, version 26.43.1 | Hands-on log [logs/phantom-mobile.md](logs/phantom-mobile.md), 2026-11-28 | first receiving address after about 5 min (clock times about 14:05 to about 14:10, taken slowly, no stopwatch) (estimate); backup: none; backup checked: not applicable; interface: not recorded; sending fee: blocked empty wallet; swap costs: blocked empty wallet; German: not recorded; help: not recorded | Raw 51 of 97 · adjusted 62.2 · coverage 85% | 3 items not verified (15 points). One timed run, one tester. |
| Phantom, Chrome extension | No hands-on log | [TODO — HUMAN OBSERVATION REQUIRED] | Raw 42 of 100 · adjusted 71.2 (not reliable: low coverage) · coverage 59% | 7 items not verified (41 points). One timed run, one tester. |
| Phantom, public facts | 46 facts from 13 official pages, opened 2026-11-28 ([data/public_facts.csv](data/public_facts.csv)) | mobile app: 9 built-in networks, 11 of 20 top assets covered; Chrome extension: 9 built-in networks, 11 of 20 top assets covered | Feeds criteria U5, U6, N1, N2, F1 to F3, S1 to S3 | 3 facts could not be verified |
<!-- score.py:observations:end -->

Details for every criterion, with the evidence behind each number: [results/results.md](results/results.md).

## What readers see

**The overview table.** One row per wallet and platform. This table is filled in by `score.py`.

<!-- score.py:overview:start -->
| Wallet | Platform | Raw score | Coverage-adjusted score | Evidence coverage | Usability | Networks and coins | Fees | Support |
|---|---|---:|---:|---:|---|---|---|---|
| Coinbase Wallet | Mobile app | 48.75 of 97 | 66.8 | 75% | 5.5 of 17 checked | 13.75 of 20 checked | 17 of 19 checked | 12.5 of 17 checked |
| Coinbase Wallet | Desktop browser (web app) | 33.25 of 100 | 71.5 (not reliable: low coverage) | 46% | 5.5 of 10 checked | 13.25 of 15.5 checked | 2 of 4 checked | 12.5 of 17 checked |
| MetaMask | Mobile app | 62.75 of 100 | 87.8 | 72% | 14 of 15 checked | 15.25 of 17.5 checked | 19 of 19 checked | 14.5 of 20 checked |
| MetaMask | Chrome extension | 74.25 of 100 | 81.1 | 92% | 25.5 of 35 checked | 15.25 of 17.5 checked | 19 of 19 checked | 14.5 of 20 checked |
| Phantom | Mobile app | 51 of 97 | 62.2 | 85% | 9 of 22 checked | 13 of 20 checked | 20 of 25 checked | 9 of 15 checked |
| Phantom | Chrome extension | 42 of 100 | 71.2 (not reliable: low coverage) | 59% | 3 of 5 checked | 13 of 20 checked | 17 of 19 checked | 9 of 15 checked |
<!-- score.py:overview:end -->

- **Raw score:** points earned. What we could not check earns nothing.
- **Evidence coverage:** the share of points we could check.
- **Coverage-adjusted score:** how the wallet did on what we checked. It can flatter a wallet with little evidence, so it is always shown next to the coverage.

**Can a reader trace a rating back to the observation? Yes.** Each scorecard in [results/results.md](results/results.md) lists every item with its result, points, evidence type and evidence. For an observation, the evidence is the log file and the field. For a public fact, it is the URL and the date we opened it. Each scorecard also has its own list of strengths, weaknesses and unverified items, including the scorecard with the highest score.

**Sample explanation text for the website (German, LIGHT UP house style):**

> **Backup-Führung.** Wenn Du eine Wallet neu einrichtest, bekommst Du einen Weg, sie wiederherzustellen, zum Beispiel eine Wiederherstellungsphrase aus 12 Wörtern. Nur damit kommst Du wieder an Deine Coins, wenn Dein Handy verloren geht. Wir prüfen, ob die App Dich diesen Schritt wirklich machen lässt, bevor Du Geld empfangen kannst, oder ob Du ihn einfach überspringen kannst. Das ist wichtig für Deine Sicherheit: Wer das Backup überspringt, kann später alles verlieren.

## Maintenance

- **Minutes spent on setup and per product during the pilot:**
  - Setup, once: about 65 minutes on the test day, from the first planning step (12:50) to the merged public facts (13:55), taken from the commit times. It covers the matrix, the log form, the scoring script and the safety check. Agreeing the plan in the team is included.
  - Public facts, per wallet: the research agent ran 5.8 minutes (Phantom), 6.7 minutes (MetaMask) and 7.0 minutes (Coinbase Wallet) without supervision. Reviewing and merging all three results took about 5 more minutes.
  - Hands-on test, per wallet and platform, as recorded by the testers:

<!-- score.py:minutes:start -->
| Wallet | Mobile app: minutes | Desktop browser: minutes |
|---|---:|---:|
| Coinbase Wallet | [TODO — HUMAN OBSERVATION REQUIRED] | [TODO — HUMAN OBSERVATION REQUIRED] |
| MetaMask | 5 | 10 |
| Phantom | 5 | [TODO — HUMAN OBSERVATION REQUIRED] |

Recorded: 3 of 6 tests, 20 minutes in total, 6.67 minutes per test on average.
<!-- score.py:minutes:end -->

- **Estimated effort for a full update and assumptions (ESTIMATE):** per wallet, two hands-on tests (mobile and extension) at the average time above, about 7 minutes of unattended agent research, about 15 minutes for a person to open and check the sources behind anything that changed, and under 1 minute to run `python score.py`. Assumptions: the matrix stays as it is, the tester already has the phone and browser ready, and one person checks the sources. Checking sources was faster today (about 5 minutes for all three) because it was done by the same tool that had just collected them; a careful person will need longer.
- **Update interval or trigger and rationale:** re-check a wallet when one of these happens, otherwise every three months.
  - A new major app version, or a new product name in the store. Today's sources show this is common: the Coinbase Wallet app was renamed to "Base App" and back, and the MetaMask and Phantom iOS apps both carry new store names.
  - A change on the supported-networks page. In 2026 alone, Phantom ended support for Monad (26 August) and Sui (24 September), and Coinbase Wallet dropped Dogecoin, Litecoin and other networks (15 August).
  - A change on the fee page or the support page.
  - A new top 20 asset list: refresh `data/asset_universe.csv` at the start of every round, never in the middle of one.
- **What a tool could flag and what a person must verify:**
  - A tool can flag: a new version number or product name in the stores, changed text on the network, fee and support pages, dead source links, and a changed top 20 list. It can also re-collect the public facts with source and date.
  - A person must verify: the setup time, the backup guidance and backup check, how clear the interface is, what the fee and swap screens really show, and whether help can be found inside the app. A person must also decide the judgement calls. Two from today: a support chat that starts with a bot was counted as a chat channel, and a store listing that says "English only" was not accepted as proof that there is no German interface.

## Possible press use

**Editorial question:** How long does it take a beginner to get from "install" to a first receiving address in a popular software wallet, and does the wallet make sure a backup exists before money can arrive?

**Sketch of the chart or table:**

| Wallet and platform | Time to first receiving address | Backup before receiving | Could it be skipped? | Published swap fee |
|---|---|---|---|---|
| one row per scorecard (six rows) | minutes:seconds, from the hands-on log | enforced / prompted / skippable / none | yes / no | from the provider's fee page, with date |

A bar chart of the six times, grouped by platform, with the backup result written on each bar, would carry the same message.

**Dated source page a journalist could cite:** [results/results.md](results/results.md) in this repository, test date 2026-11-28, matrix version 1.0-pilot. It links every number to a hands-on log or to an official page with access date. For publication, LIGHT UP would move it to a dated page of its own.

**Sample, coverage and limitations needed to publish the finding:**

- Sample: three wallets, two platforms each, one timed run per wallet and platform, one tester per platform, on 2026-11-28. The wallets were picked by the team. They are not a market sample.
- Coverage: the evidence coverage of every scorecard is shown next to its score. Public facts come only from the providers' own pages.
- Not ready to publish as it stands. Before a publication, each setup should be timed at least three times by different people, on Android as well as iPhone, and the app versions must be stated. The fee screens need a test with a small balance, because an empty wallet cannot open them. Until then the result is an example of the method, not a ranking.
- The published swap fees are already citable today, each with source and date: MetaMask 0.875%, Phantom 0.85% on most swaps, Coinbase Wallet "up to 1%".
