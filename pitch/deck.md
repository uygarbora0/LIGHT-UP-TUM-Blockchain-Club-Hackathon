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
footer: "ClaudesPlan · Software Wallets, Track 2, Focus B · test date 2026-11-28 · not a security rating, not a recommendation"
---

<!-- DRAFT. Every [PLACEHOLDER ...] must be replaced with a real result from the hands-on logs before this deck is exported. -->

# One real setup, timed

<div class="big">

**[PLACEHOLDER: opening example. One real observation from a hands-on log, in the form "Wallet X, platform: minutes:seconds from install to the first receiving address. Backup: enforced / prompted / skippable."]**

</div>

<span class="small">Source: our hands-on log, 2026-11-28. A software wallet comparison, built from scratch. Team ClaudesPlan: Luka, Fırat, Uygar.</span>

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

# Results: three wallets, two platforms, six scorecards

<!-- score.py:compact:start -->
**[PLACEHOLDER: results table. `python score.py` fills it in when all six hands-on logs are present. Logs still missing: 3 of 6.]**
<!-- score.py:compact:end -->

- **[PLACEHOLDER: key observation 1, from the logs, for example the fastest and slowest setup inside one platform]**
- **[PLACEHOLDER: key observation 2, backup guidance: which wallets enforced, prompted or let the tester skip]**
- **[PLACEHOLDER: key observation 3, one weakness of the highest-scoring scorecard]**

<span class="small">Raw = points earned, unchecked items earn nothing. Coverage = share of points we could check. Adjusted = result on what we checked. Full evidence: results/results.md.</span>

---

# What LIGHT UP can use on Monday

- **The matrix** (MATRIX.md): criteria, time bands, points, evidence rules.
- **The log form** and **one script**: `python score.py` turns logs and sources into the results page.
- **Effort per wallet:** **[PLACEHOLDER: average hands-on minutes per test, from the logs]** per hands-on test, plus about 7 minutes of unattended fact collection and a source check by a person.
- **Update triggers we found in today's sources:**
  - Phantom ended Monad and Sui support in August and September 2026.
  - Coinbase Wallet became "Base App" and then Coinbase Wallet again, and dropped Dogecoin and Litecoin.
  - A tool can flag such changes. A person checks the screens.

---

# Limits: what this pilot does not show

- **Three wallets, one timed run each.** An example, not an average.
- **One tester per platform.** Fair inside a platform, not across platforms.
- **Empty wallets.** Some fee screens would not open. Those results rest on the providers' help pages or stay "not verified".
- **Not tested:** support response time, Android, security.
- **[PLACEHOLDER: what stayed unverified, from the results: number of items and the lowest evidence coverage]**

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
