# Pitch script

The slides carry one message each. Everything else is said aloud and stands here. The sentences between the `score.py` markers are written by `python score.py` from the current results. Do not edit them by hand. No number may be said unless it is in `results/results.md`.

- Team ClaudesPlan · Software Wallets, Track 2, Focus B
- Slot: 5 minutes. Target: **4:30**, which leaves 30 seconds of room.
- Deck: [deck.pdf](deck.pdf), 7 slides.
- Length: about 655 spoken words. That is about 4:31 at a calm 145 words a minute. It has not been timed aloud yet.

| Slide | Topic | Target | Running total |
|---|---|---:|---:|
| 1 | Five minutes. No backup. | 0:30 | 0:30 |
| 2 | No software wallet comparison yet | 0:25 | 0:55 |
| 3 | 100 points, with the source re-check example | 0:50 | 1:45 |
| 4 | 3 wallets × 2 platforms | 0:25 | 2:10 |
| 5 | The six scorecards | 0:50 | 3:00 |
| 6 | Three findings | 0:40 | 3:40 |
| 7 | Ready to reuse, limits, next steps | 0:50 | 4:30 |

---

## Slide 1 · Five minutes. No backup. · 0:30

**Say:**
"This afternoon one of us installed Phantom on an iPhone. About five minutes later, the first receiving address was on screen. In those five minutes the app never asked for a backup. The recovery phrase exists, but the tester only found it later, in the account settings. MetaMask in Chrome did the opposite: it enforced the backup and quizzed the words first. We are ClaudesPlan, and we built a software wallet comparison from scratch."

**Key message:** We looked at something a beginner cares about, and we can show where it comes from.

**Transition:** "Why did this need building?"

## Slide 2 · No software wallet comparison yet · 0:25

**Say:**
"LIGHT UP tests 44 hardware wallets. There is no software wallet comparison yet, although many beginners start with an app or a browser extension. The hardware matrix cannot simply be reused: 60 of its 100 points are security, and part of it needs a device. So a beginner cannot look up how fast the setup is, whether the app asks for a backup, what it costs, and who helps."

**Key message:** There is a gap exactly where beginners start.

**Transition:** "So we wrote a matrix for those four things."

## Slide 3 · 100 points, rules set before testing · 0:50

**Say:**
"100 points: usability 35, networks and coins 20, fees 25, support 20. Of the 24 hardware criteria we kept 6, adapted 11 and dropped 7. Security stays its own topic. The matrix was committed before the first test. Later clarifications are in the change log, with the time.

People test, agents collect. Every result is an observation, a public fact with source and date, or not verified. And not verified never counts as 'missing'.

*(15 seconds, the re-check example)* This afternoon a second check reported a different network list for Coinbase Wallet than ours. Because our row had the exact URL and the time, we re-opened the page, quoted it, and settled it in minutes."

**Key message:** Every point can be traced, and a disputed fact can be settled.

**Transition:** "Here is what we tested."

## Slide 4 · 3 wallets × 2 platforms · 0:25

**Say:**
"Three wallets: Coinbase Wallet, MetaMask and Phantom. Each on the iPhone, tested by Luka, and as a Chrome extension, tested by Uygar. Six hands-on tests, with new, empty wallets and no real money. One tester per platform, so times compare inside a platform only. A hands-on test took <!-- score.py:effort:start --> about 9 minutes on average (recorded for 4 of 6 tests) <!-- score.py:effort:end -->."

**Key message:** A small pilot, run by people, the same way for every wallet.

**Transition:** "Here is what came out."

## Slide 5 · The six scorecards · 0:50

**Say:**
"Six scorecards. Points are the raw score: anything we could not check earns nothing. The rating is the same number in LIGHT UP's format, points divided by ten. Coverage is the share of points we could check. <!-- score.py:say_coverage:start --> Evidence coverage runs from 58 to 94 percent. <!-- score.py:say_coverage:end --> So read score and coverage together.

<!-- score.py:say_top:start -->
The highest raw score is MetaMask, Chrome extension, with 74.25 of 100. It still loses points on setup time and support in German.
<!-- score.py:say_top:end -->

Every wallet loses points: Coinbase Wallet and Phantom on backup guidance on the iPhone, MetaMask on setup time in Chrome. A higher score means better on these criteria. It does not mean safer, and it is not a recommendation."

**Key message:** Six scorecards, with weak points visible for every wallet, also for the one with the highest score.

**Transition:** "Three things stood out."

## Slide 6 · Three findings · 0:40

**Say:**
"One: backup. The Chrome extensions of MetaMask and Coinbase Wallet enforced the backup and checked the words. Coinbase Wallet and Phantom on the iPhone, and Phantom in Chrome, showed no backup step.

Two: the same wallet differs by platform. The Coinbase Wallet extension still offers Dogecoin and Litecoin, which the app dropped in August. MetaMask was fully German on the iPhone; in Chrome our tester did not find a language option.

Three: on the iPhone, all three apps show trading and prediction features next to the wallet. That is an observation, not a score."

**Key message:** The differences a beginner meets are in the backup, the platform and what the app puts first.

**Transition:** "What can LIGHT UP do with this?"

## Slide 7 · Ready to reuse · 0:50

**Say:**
"Four things are ready to reuse: the matrix, the log form, one script, and the public facts with source and date. Collecting the facts took about seven minutes per wallet, unattended, plus a person who checks the sources. And we found real reasons to re-check: Phantom ended support for two networks in August and September, and Coinbase Wallet was renamed twice.

The limits. Three wallets, one run each: an example, not an average. <!-- score.py:times:start --> 3 of 6 setup times are scored, all as estimates. 3 are not scored at all. <!-- score.py:times:end --> The wallets were empty, so no tester saw a fee screen. Not tested: support response time, Android, security. Next round: three timed runs per wallet, a small balance for the fee screens, Android, and a security section. Then the weights go to the community. Thank you."

**Key message:** Usable now, with honest limits and a clear next step.

**Transition:** Questions.

---

## Before the pitch

- Read the script aloud once with a timer. If it runs over 4:40, drop the re-check example on slide 3 or the update triggers on slide 7.
- Every number said aloud must be the same as in the deck and in `results/results.md`. The generated sentences take care of the scores.
- Answers for the Q&A are in `results/results.md`: each scorecard has its own strengths, weaknesses and unverified items.

---

## Likely questions

**Why did you not test the fees?**
The brief asks for new, empty wallets and no real transactions, and with an empty wallet no tester could open a fee screen. So fee results come from the providers' own help pages, labelled as public facts, or stay not verified. The next round should test with a small balance.

**Why is MetaMask's adjusted score so high compared with its raw score?**
<!-- score.py:say_adjusted:start -->
The adjusted score counts only what we could check. MetaMask, mobile app, has the highest adjusted score, 87.8, but only 72 percent of its points were checked, and its raw score is 62.75 of 100. That is why raw score and coverage always stand next to the adjusted score.
<!-- score.py:say_adjusted:end -->
On the MetaMask iPhone app, setup time and backup of the route the wallet offers first were not tested, so those points are unchecked, not lost.

**Were the rules really set before testing?**
The matrix with all criteria, bands and points was committed before the first log arrived. After that we added clarifications where a log raised a case the rules did not cover, for example clock times instead of a stopwatch. Each one is in the change log of MATRIX.md with its time. No points were moved.

**How can LIGHT UP reuse this?**
Take MATRIX.md as the rating rules, give testers the log form, put the public facts with source and date into the CSV file, and run `python score.py`. Per wallet, a hands-on test took <!-- score.py:effort:start --> x <!-- score.py:effort:end --> plus about seven minutes of unattended fact collection and a source check by a person.

**Why does Coinbase Wallet have two different network lists, app and extension?**
They behave like two product generations. The official help page says the app dropped Dogecoin, Litecoin and other networks on 15 August 2026, and that this change only affects the app. Our tester still saw Dogecoin and Litecoin in the extension. We score each platform on its own evidence and list the difference in the results.
