# Pitch script

The lines between the `score.py` markers are written by `python score.py` from the current results. Do not edit them by hand. No number may be said unless it is in `results/results.md`.

- Team ClaudesPlan · Software Wallets, Track 2, Focus B
- Slot: 5 minutes. Target: **4:30**, which leaves 30 seconds of room.
- Deck: [deck.pdf](deck.pdf), 7 slides.

| Slide | Topic | Target | Running total |
|---|---|---:|---:|
| 1 | One real setup, timed | 0:25 | 0:25 |
| 2 | The problem | 0:30 | 0:55 |
| 3 | Our method, with the source re-check example | 0:55 | 1:50 |
| 4 | Results | 1:00 | 2:50 |
| 5 | What LIGHT UP can use | 0:40 | 3:30 |
| 6 | Limits | 0:30 | 4:00 |
| 7 | Conclusion | 0:30 | 4:30 |

---

## Slide 1 · One real setup, timed · 0:25

**Say:**
"This afternoon one of us installed Phantom on an iPhone. About five minutes later, the first receiving address was on screen. In those five minutes there was no backup step at all. A 24-word recovery phrase exists, but the tester only found it later, in the account settings. That is one line from our test log. We are ClaudesPlan, and we built a software wallet comparison from scratch."

**Key message:** We measured something a beginner cares about, and we can show where the number comes from.

**Transition:** "Why did this need building?"

## Slide 2 · The problem · 0:30

**Say:**
"Many beginners do not start with a hardware wallet. They start with an app on the phone or an extension in the browser. LIGHT UP tests 44 hardware wallets, but has no software wallet comparison yet. The hardware matrix cannot simply be reused: 60 of its 100 points are security, and part of it needs a device. So a beginner cannot look up four things: how fast am I set up, does the app make me back up, what will it cost, and who helps me."

**Key message:** There is a gap exactly where beginners start.

**Transition:** "So we wrote a matrix for those four things."

## Slide 3 · Our method · 0:55

**Say:**
"100 points: usability 35, networks and coins 20, fees 25, support 20. We went through all 24 criteria of the hardware matrix: 6 we kept, 11 we adapted, 7 we dropped. Security stays its own topic.

The rule was: people test, agents collect. Two of us did every test by hand. Agents collected public facts from the providers' own pages. Every result is an observation, a public fact with source and date, or not verified. Not verified never counts as 'the feature is missing'.

*(15 seconds, the re-check example)* Here is why that matters. This afternoon a second check reported a different network list for Coinbase Wallet than we had. Because our row had the exact URL and the time, we re-opened the page, quoted it, and settled it in minutes. Without source and date, that would have been one opinion against another."

**Key message:** Every point can be traced, and a disputed fact can be settled.

**Transition:** "Here is what came out."

## Slide 4 · Results · 1:00

**Say:**
"Three wallets, each on the iPhone app and in Chrome: six scorecards. We do not merge phone and browser, because they can behave differently.

Each scorecard has three numbers. The raw score: what we could not check earns nothing. The evidence coverage: how much we could check. And the adjusted score: how the wallet did on what we checked. We show all three, because the adjusted score alone can flatter a wallet we know little about.

What did we see? On the iPhone, the login-based setups of Coinbase Wallet and Phantom showed no backup step. In Chrome, MetaMask enforced the backup and quizzed the words. Where our testers checked the Receive list, it matched the official network page for all seven coins. And the best scorecard has weak points too:

<!-- score.py:topweak:start -->
- **Highest raw score of the 4 tested scorecards: MetaMask, Chrome extension, 74.25 of 100.** It still loses points on time from download to first receiving address (4 of 10) and support in German (2.5 of 5).
<!-- score.py:topweak:end -->

One note: Coinbase Wallet in the browser was tested as the web app, not the extension.

A higher score means better on these criteria. It does not mean safer, and it is not a recommendation."

**Key message:** Six comparable scorecards, with the weak points visible, also for the best one.

**Transition:** "What can LIGHT UP do with this?"

## Slide 5 · What LIGHT UP can use · 0:40

**Say:**
"Three things are ready to reuse: the matrix, the log form, and one script. You fill in the form, run `python score.py`, and get the results page with every source.

The effort: a hands-on test took <!-- score.py:effort:start --> about 7.5 minutes on average (recorded for 2 of 6 tests) <!-- score.py:effort:end -->, about seven minutes of unattended fact collection per wallet, and a person who checks the sources.

And we found real reasons to re-check. Phantom ended support for two networks in August and September. Coinbase Wallet was renamed and renamed back, and dropped Dogecoin and Litecoin. A tool can flag such changes. A person has to look at the screens."

**Key message:** It is maintainable, and we know what triggers an update.

**Transition:** "Now the honest part."

## Slide 6 · Limits · 0:30

**Say:**
"This is a pilot. Three wallets, one timed run each: an example, not an average. One tester per platform, so times compare inside a platform, not across. The wallets were empty, so some fee screens would not open, and those results rest on the providers' help pages or stay not verified.

<!-- score.py:limits:start -->
- **Hands-on logs received: 4 of 6.** Evidence coverage of the tested scorecards runs from 46% (Coinbase Wallet, desktop browser (web app)) to 92% (MetaMask, Chrome extension). The rest is not verified.
<!-- score.py:limits:end -->

We did not test support response time, Android, or security."

**Key message:** We say what we do not know.

**Transition:** "So, what should happen next?"

## Slide 7 · Conclusion · 0:30

**Say:**
"LIGHT UP can adopt three things now: a software wallet matrix with measured criteria, three numbers per scorecard, and a form and script that tie every rating to a log or a dated source. For the next round: three timed runs per wallet with different testers, fee screens with a small balance, support response time, and a security section, which is also where the question of cloud backups belongs. Then the weights go to the community. Thank you."

**Key message:** Usable now, with a clear next step.

**Transition:** Questions.

---

## Before the pitch

- Run `python score.py` once more, so the generated lines match the final results. If a hands-on test is missing, say so on slide 4: "this part of the pilot is still in progress".
- Read the script aloud once with a timer. If it runs over 4:40, cut the second sentence of slide 2 and the network examples on slide 5.
- Check that every number said aloud is the same as in the deck and in `results/results.md`.
