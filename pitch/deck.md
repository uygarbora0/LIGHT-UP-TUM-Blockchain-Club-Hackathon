---
marp: true
paginate: true
size: 16:9
style: |
  section { font-family: "Segoe UI", Arial, sans-serif; font-size: 26px; padding: 44px 64px; color: #1c2430; background: #ffffff; }
  h1 { font-size: 42px; color: #14324f; margin-bottom: 0.3em; }
  table { font-size: 20px; border-collapse: collapse; margin-top: 0.4em; }
  th { background: #14324f; color: #ffffff; padding: 6px 12px; }
  td { padding: 6px 12px; border-bottom: 1px solid #c9d2db; }
  strong { color: #14324f; }
  .big { font-size: 36px; line-height: 1.3; color: #14324f; }
  .small { font-size: 18px; color: #4a5a6a; }
  .box { background: #eef3f8; border-left: 6px solid #14324f; padding: 10px 18px; font-size: 22px; margin-top: 0.5em; }
  footer { font-size: 15px; color: #6b7785; }
  section.dense { font-size: 21px; padding-top: 34px; }
  section.dense h1 { font-size: 36px; margin-bottom: 0.2em; }
  section.dense table { font-size: 18px; margin-top: 0.2em; }
  section.dense td, section.dense th { padding: 3px 12px; }
  section.dense .small { font-size: 16px; }
footer: "ClaudesPlan · Software Wallets, Track 2, Focus B · test date 2026-11-28 · not a security rating, not a recommendation"
---

# One real setup, from our test log

<div class="big">

**Phantom, iPhone app:** about 5 minutes from install to the first receiving address. Backup step during setup: **none**. A 24-word recovery phrase exists. The tester only found it later, under Account.

</div>

<span class="small">Source: hands-on log logs/phantom-mobile.md, 2026-11-28. Time from clock times, no stopwatch. A software wallet comparison, built from scratch. Team ClaudesPlan: Luka, Fırat, Uygar.</span>

---

# The problem

- Many beginners start with an **app or a browser extension**, not with a device.
- LIGHT UP tests 44 hardware wallets. There is **no software wallet comparison** yet.
- The hardware matrix gives **60 of 100 points to security**, and part of it needs a device: secure element, touchscreen, cable.
- So a beginner cannot yet look up: how fast am I set up, does the app make me back up, what will it cost me, who helps me?

---

# Our method: 100 points, every one traceable

| Usability | Networks and coins | Fees | Support |
|:---:|:---:|:---:|:---:|
| **35** | **20** | **25** | **20** |
| setup time, backup, clarity, German, platforms | built-in networks, top 20 assets | sending fee shown, swap fee, adjustable fee | channels, German, help articles, in-app help |

- From LIGHT UP's 24 hardware criteria: **6 kept, 11 adapted, 7 dropped**. Security stays a separate topic.
- **People test, agents collect.** Each result is an *observation*, a *public fact* with source and date, or *not verified*. "Not verified" never counts as "missing".

<div class="box">

**Why source and date?** A second check read a different network list for Coinbase Wallet than our data. We re-opened the exact URL, quoted the live page and settled it in minutes.

</div>

---

<!-- _class: dense -->

# Results: three wallets, two platforms

<!-- score.py:compact:start -->
| Wallet | Platform | Raw score | Rating out of 10 | Adjusted | Evidence coverage |
|---|---|---:|---:|---:|---:|
| Coinbase Wallet | Mobile app | 48.75 of 97 | 5.0 | 66.8 | 75% |
| Coinbase Wallet | Chrome extension | 48.75 of 100 | 4.9 | 84.8 | 58% |
| MetaMask | Mobile app | 62.75 of 100 | 6.3 | 87.8 | 72% |
| MetaMask | Chrome extension | 74.25 of 100 | 7.4 | 81.1 | 92% |
| Phantom | Mobile app | 51 of 97 | 5.3 | 62.2 | 85% |
| Phantom | Chrome extension | 58.5 of 97 | 6.0 | 64.3 | 94% |
<!-- score.py:compact:end -->

- **Backup:** the Chrome extensions of MetaMask and Coinbase Wallet enforced it and checked the words. Coinbase Wallet and Phantom on the iPhone, and Phantom in Chrome, showed no backup step.
- **Receive lists** matched the official pages in 5 of 6 tests. The Coinbase Wallet extension still offers Dogecoin and Litecoin, which the app dropped in August.
<!-- score.py:weak_each:start -->
- **Every wallet loses points.** Coinbase Wallet: backup guidance, mobile app (0 of 7). MetaMask: setup time, Chrome extension (4 of 10). Phantom: backup guidance, mobile app (0 of 7). Highest raw score: MetaMask, Chrome extension, 74.25 of 100.
<!-- score.py:weak_each:end -->

<span class="small">Raw: unchecked items earn nothing. Rating: raw score as points ÷ 10 of the maximum, LIGHT UP format. Adjusted: result on what was checked. Scores apply to our criteria only. Evidence: results/results.md.</span>

---

# What LIGHT UP can use on Monday

- **The matrix** (MATRIX.md): criteria, time bands, points, evidence rules.
- **The log form** and **one script**: `python score.py` turns logs and sources into the results page.
- **Effort per wallet:** a hands-on test took <!-- score.py:effort:start --> about 9 minutes on average (recorded for 4 of 6 tests) <!-- score.py:effort:end --> plus about 7 minutes of unattended fact collection and a source check by a person.
- **Update triggers we found in today's sources:**
  - Phantom ended Monad and Sui support in August and September 2026.
  - Coinbase Wallet became "Base App" and then Coinbase Wallet again, and dropped Dogecoin and Litecoin.
  - A tool can flag such changes. A person checks the screens.

---

<!-- _class: dense -->

# Limits: what this pilot does not show

- **Three wallets, one run each.** An example, not an average.
- **Clock times, not a stopwatch.** Estimates are scored at the slowest time the clock times allow. <!-- score.py:times:start --> 3 of 6 setup times are scored, all as estimates. 3 are not scored at all. <!-- score.py:times:end -->
- **One tester per platform.** Fair inside a platform, not across platforms.
- **Empty wallets: no tester saw a fee screen.** Fee results rest on the providers' help pages or stay "not verified".
- **Coinbase Wallet extension:** tested, but its setup time was not measured.
- **Not tested:** support response time, Android, security.
<!-- score.py:limits:start -->
- **Hands-on logs received: 6 of 6.** Evidence coverage of the tested scorecards runs from 58% (Coinbase Wallet, Chrome extension) to 94% (Phantom, Chrome extension). The rest is not verified.
<!-- score.py:limits:end -->

---

# Conclusion

**Adopt now**
- A software wallet matrix with measured criteria: setup time and backup guidance.
- Three numbers per scorecard: raw score, evidence coverage, adjusted score.
- A log form and a script, so every rating links to a log or a dated source.

**Improve in the next round**
- Three timed runs per wallet, different testers, Android too.
- Fee screens with a small balance. Support response time.
- A security section, including where the backup is stored. Then the weights go to the community.
