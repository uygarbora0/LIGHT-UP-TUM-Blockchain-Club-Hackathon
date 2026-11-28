---
marp: true
paginate: true
size: 16:9
style: |
  section { background:#0e0e0e; color:#f5f5f5; font-family:'Space Grotesk','Inter','Segoe UI',Arial,sans-serif; padding:56px 72px; font-size:26px; }
  h1 { color:#ffffff; font-size:52px; font-weight:700; margin:0 0 18px; line-height:1.1; }
  h2 { color:#ffffff; font-size:40px; font-weight:700; margin:0 0 16px; }
  h6 { color:#F2703A; font-size:15px; letter-spacing:2px; text-transform:uppercase; font-weight:600; margin:0 0 6px; }
  strong { color:#F2703A; }
  a { color:#F2703A; }
  table { border-collapse:collapse; font-size:20px; width:100%; }
  th { background:#1c1c1c; color:#F2703A; text-align:left; padding:8px 10px; border-bottom:2px solid #F2703A; }
  td { background:#161616; padding:7px 10px; border-bottom:1px solid #2a2a2a; }
  blockquote { background:#1a1a1a; border:1px solid #2e2e2e; border-left:4px solid #F2703A; border-radius:10px; padding:14px 20px; margin:12px 0; color:#e8e8e8; font-style:normal; }
  .big { color:#F2703A; font-size:72px; font-weight:700; line-height:1; }
  .cards { display:flex; gap:18px; }
  .card { flex:1; background:#1a1a1a; border:1px solid #2e2e2e; border-radius:12px; padding:18px 20px; }
  section::after { color:#777; font-size:14px; }
  footer { color:#888; font-size:14px; }
  table { display:table; margin:10px 0; }
  section table th, section table td { border:0; border-bottom:1px solid #2a2a2a; }
  section table th { border-bottom:2px solid #F2703A; }
  h1 strong { color:#F2703A; }
  section.dense .card { font-size:20px; padding:14px 18px; }
  section.tight { font-size:19px; padding:26px 64px 44px; }
  section.tight h1 { font-size:34px; margin-bottom:6px; }
  section.tight table { font-size:17px; margin:4px 0; }
  section.tight td, section.tight th { padding:3px 10px; }
  section.tight ul { margin:4px 0; }
  section.tight li { margin:2px 0; }
  section.tight .small { font-size:14px; }
  code { background:#1c1c1c; color:#f5f5f5; }
  .card { font-size:22px; }
  .card p { margin:0 0 6px; }
  .card ul { margin:6px 0 0; padding-left:22px; }
  .small { font-size:17px; color:#9a9a9a; }
  .sub { font-size:22px; color:#bdbdbd; }
  section.dense { font-size:21px; padding:36px 64px 48px; }
  section.dense h1 { font-size:38px; margin-bottom:10px; }
  section.dense table { font-size:18px; margin:6px 0; }
  section.dense td, section.dense th { padding:4px 10px; }
  section.dense .small { font-size:15px; }
  section.dense blockquote { padding:10px 18px; margin:8px 0; }
footer: 'ClaudesPlan · LIGHT UP × TUM Blockchain Club Hackathon · 28 Nov 2026 · not a security rating, not a recommendation'
---

###### Opening

# One real setup, from our test log

<span class="sub">Software Wallets · Focus B: Usability, features and pilot</span>

**Phantom, iPhone app:**

<span class="big">about 5 minutes</span> from install to the first receiving address.

> Backup step during setup: **none**. A 24-word recovery phrase exists. The tester only found it later, under Account.

<span class="small">Source: hands-on log logs/phantom-mobile.md, 2026-11-28. Time from clock times, no stopwatch. A software wallet comparison, built from scratch. Team ClaudesPlan: Luka, Fırat, Uygar.</span>

---

###### The gap

# The problem

<div class="cards">
<div class="card">

Many beginners start with an **app or a browser extension**, not with a device.

</div>
<div class="card">

LIGHT UP tests <span class="big">44</span> hardware wallets. There is **no software wallet comparison** yet.

</div>
<div class="card">

The hardware matrix gives **60 of 100 points to security**, and part of it needs a device: secure element, touchscreen, cable.

</div>
</div>

> So a beginner cannot yet look up: how fast am I set up, does the app make me back up, what will it cost me, who helps me?

---

<!-- _class: dense -->

###### How we rate

# Our method: **100 points**, every one traceable

| Usability | Networks and coins | Fees | Support |
|:---:|:---:|:---:|:---:|
| **35** | **20** | **25** | **20** |
| setup time, backup, clarity, German, platforms | built-in networks, top 20 assets | sending fee shown, swap fee, adjustable fee | channels, German, help articles, in-app help |

<div class="cards">
<div class="card">

From LIGHT UP's 24 hardware criteria: **6 kept, 11 adapted, 7 dropped**. Security stays a separate topic.

</div>
<div class="card">

**People test, agents collect.** Each result is an *observation*, a *public fact* with source and date, or *not verified*. "Not verified" never counts as "missing".

</div>
</div>

> **Why source and date?** A second check read a different network list for Coinbase Wallet than our data. We re-opened the exact URL, quoted the live page and settled it in minutes.

---

<!-- _class: tight -->

###### Results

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

<!-- _class: dense -->

###### For LIGHT UP

# What LIGHT UP can use on Monday

<div class="cards">
<div class="card">

**The matrix** (MATRIX.md): criteria, time bands, points, evidence rules.

</div>
<div class="card">

**The log form** and **one script**: `python score.py` turns logs and sources into the results page.

</div>
<div class="card">

**Effort per wallet:** a hands-on test took <!-- score.py:effort:start --> about 9 minutes on average (recorded for 4 of 6 tests) <!-- score.py:effort:end --> plus about 7 minutes of unattended fact collection and a source check by a person.

</div>
</div>

**Update triggers we found in today's sources:**
- Phantom ended Monad and Sui support in August and September 2026.
- Coinbase Wallet became "Base App" and then Coinbase Wallet again, and dropped Dogecoin and Litecoin.

> A tool can flag such changes. A person checks the screens.

---

<!-- _class: dense -->

###### Limits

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

###### Next steps

# Conclusion

<div class="cards">
<div class="card">

**Adopt now**
- A software wallet matrix with measured criteria: setup time and backup guidance.
- Three numbers per scorecard: raw score, evidence coverage, adjusted score.
- A log form and a script, so every rating links to a log or a dated source.

</div>
<div class="card">

**Improve in the next round**
- Three timed runs per wallet, different testers, Android too.
- Fee screens with a small balance. Support response time.
- A security section, including where the backup is stored. Then the weights go to the community.

</div>
</div>
