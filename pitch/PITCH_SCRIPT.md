# Pitch script

The sentences between the `score.py` markers are written by `python score.py` from the current results. Do not edit them by hand. No number may be said unless it is in `results/results.md`.

- Team ClaudesPlan · Software Wallets, Track 2, Focus B
- Slot: 5 minutes. Target: **4:30**, which leaves 30 seconds of room.
- Deck: [deck.pdf](deck.pdf), 7 slides.
- Length: about 665 spoken words. That is about 4:35 at a calm 145 words a minute. It has not been timed aloud yet.

| Slide | Topic | Target | Running total |
|---|---|---:|---:|
| 1 | One real setup, from our test log | 0:25 | 0:25 |
| 2 | The problem | 0:30 | 0:55 |
| 3 | Our method, with the source re-check example | 0:50 | 1:45 |
| 4 | Results | 1:05 | 2:50 |
| 5 | What LIGHT UP can use | 0:40 | 3:30 |
| 6 | Limits | 0:35 | 4:05 |
| 7 | Conclusion | 0:25 | 4:30 |

---

## Slide 1 · One real setup, from our test log · 0:25

**Say:**
"This afternoon one of us installed Phantom on an iPhone. About five minutes later, the first receiving address was on screen. In those five minutes there was no backup step at all. The recovery phrase exists, but the tester only found it later, in the account settings. That is one line from our test log. We are ClaudesPlan, and we built a software wallet comparison from scratch."

**Key message:** We looked at something a beginner cares about, and we can show where it comes from.

**Transition:** "Why did this need building?"

## Slide 2 · The problem · 0:30

**Say:**
"Many beginners start with an app or a browser extension, not with a hardware wallet. LIGHT UP tests 44 hardware wallets, but has no software wallet comparison yet. The hardware matrix cannot simply be reused: 60 of its 100 points are security, and part of it needs a device. So a beginner cannot look up: how fast am I set up, does the app make me back up, what will it cost, who helps me."

**Key message:** There is a gap exactly where beginners start.

**Transition:** "So we wrote a matrix for those four things."

## Slide 3 · Our method · 0:50

**Say:**
"100 points: usability 35, networks and coins 20, fees 25, support 20. Of the 24 hardware criteria we kept 6, adapted 11 and dropped 7. Security stays its own topic.

The rule was: people test, agents collect. Every result is an observation, a public fact with source and date, or not verified. And not verified never counts as 'missing'.

*(15 seconds, the re-check example)* Here is why that matters. This afternoon a second check reported a different network list for Coinbase Wallet than ours. Because our row had the exact URL and the time, we re-opened the page, quoted it, and settled it in minutes. Without source and date, it would have been one opinion against another."

**Key message:** Every point can be traced, and a disputed fact can be settled.

**Transition:** "Here is what came out."

## Slide 4 · Results · 1:05

**Say:**
"Three wallets, each on the iPhone and as a Chrome extension: six hands-on tests, six scorecards.

Each scorecard has three numbers: the raw score, where anything unchecked earns nothing, also shown as a rating out of ten, the way LIGHT UP shows it; the evidence coverage; and the adjusted score, how the wallet did on what we checked. We show all three, because the adjusted score alone can flatter a wallet we know little about.

The Chrome extensions of MetaMask and Coinbase Wallet enforced the backup and checked the words. Coinbase Wallet and Phantom on the iPhone, and Phantom in Chrome, showed no backup step. And the Coinbase Wallet extension still offers Dogecoin and Litecoin, which the app dropped in August.

<!-- score.py:say_top:start -->
The highest raw score is MetaMask, Chrome extension, with 74.25 of 100. It still loses points on setup time and support in German.
<!-- score.py:say_top:end -->

A higher score means better on these criteria. It does not mean safer, and it is not a recommendation."

**Key message:** Six scorecards, with weak points visible for every wallet, also for the one with the highest score.

**Transition:** "What can LIGHT UP do with this?"

## Slide 5 · What LIGHT UP can use · 0:40

**Say:**
"Three things are ready to reuse: the matrix, the log form, and one script. Fill in the form, run the script, and you get the results page with every source.

The effort per wallet: a hands-on test took <!-- score.py:effort:start --> about 9 minutes on average (recorded for 4 of 6 tests) <!-- score.py:effort:end --> plus about seven minutes of unattended fact collection, and a person who checks the sources.

And we found real reasons to re-check. Phantom ended support for two networks in August and September. Coinbase Wallet was renamed twice and dropped Dogecoin and Litecoin. A tool can flag such changes. A person has to look at the screens."

**Key message:** It is maintainable, and we know what triggers an update.

**Transition:** "Now the honest part."

## Slide 6 · Limits · 0:35

**Say:**
"Three wallets, one run each: an example, not an average. Our testers noted clock times, not stopwatch readings. <!-- score.py:times:start --> 3 of 6 setup times are scored, all as estimates. 3 are not scored at all. <!-- score.py:times:end --> One tester per platform, so times compare inside a platform only. The wallets were empty, so no tester saw a fee screen. For the Coinbase Wallet extension, the setup time was not measured. <!-- score.py:say_coverage:start --> Evidence coverage runs from 58 to 94 percent. <!-- score.py:say_coverage:end --> Not tested: support response time, Android, security."

**Key message:** We say what we do not know.

**Transition:** "So, what should happen next?"

## Slide 7 · Conclusion · 0:25

**Say:**
"LIGHT UP can adopt three things now. A software wallet matrix with measured criteria. Three numbers per scorecard. And a form and a script that tie every rating to a log or a dated source. Next round: three timed runs per wallet, fee screens with a small balance, and a security section. Then the weights go to the community. Thank you."

**Key message:** Usable now, with a clear next step.

**Transition:** Questions.

---

## Before the pitch

- Read the script aloud once with a timer. If it runs over 4:40, drop the middle paragraph of slide 4 (the three numbers are on the slide) or the Coinbase sentence on slide 5.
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

**How can LIGHT UP reuse this?**
Take MATRIX.md as the rating rules, give testers the log form, put the public facts with source and date into the CSV file, and run `python score.py`. Per wallet, a hands-on test took <!-- score.py:effort:start --> x <!-- score.py:effort:end --> plus about seven minutes of unattended fact collection and a source check by a person.

**Why does Coinbase Wallet have two different network lists, app and extension?**
They behave like two product generations. The official help page says the app dropped Dogecoin, Litecoin and other networks on 15 August 2026, and that this change only affects the app. Our tester still saw Dogecoin and Litecoin in the extension. We score each platform on its own evidence and list the difference in the results.
