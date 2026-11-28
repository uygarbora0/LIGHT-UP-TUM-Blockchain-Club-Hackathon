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
  section.meme { padding:0; background:#000; align-items:center; justify-content:center; }
  .memebox { position:relative; width:781px; height:640px; margin:0 auto; }
  .memebox img { width:100%; height:100%; display:block; }
  .memebox .cover { position:absolute; left:0; right:0; bottom:0; height:23%; background:linear-gradient(to bottom, rgba(8,8,8,0) 0, #080808 9%, #080808 100%); color:#fff; font-family:Arial,Helvetica,sans-serif; font-weight:700; font-size:138px; line-height:1; display:flex; align-items:center; justify-content:center; }
  section.title h1 { font-size:80px; font-weight:600; line-height:1.08; margin:8px 0 22px; }
  section.title h1 strong { font-weight:600; }
  section.title .sub { font-size:28px; color:#f5f5f5; }
  section.title blockquote { border:1px solid #F2703A; display:inline-block; font-size:20px; padding:12px 22px; margin-top:22px; }
  .cards.lg .card { font-size:30px; font-weight:600; text-align:center; padding:30px 20px; }
  .cards.lg .big { display:block; margin-bottom:10px; }
  .cards { margin:18px 0; }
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

<!-- _class: title -->
<!-- _paginate: false -->
<!-- _footer: 'Luka, Fırat, Uygar · LIGHT UP × TUM Blockchain Club · 28 Nov 2026' -->

###### Software Wallets · Focus B · Team ClaudesPlan

# Phantom: **5 minutes**<br>to first address

<span class="sub">One real iPhone setup, from our test log</span>

> Backup step during setup: **none**. The recovery phrase was only found later.

---

###### The gap

# No software wallet comparison yet

<div class="cards lg">
<div class="card"><span class="big">44</span>hardware wallets tested</div>
<div class="card"><span class="big">0</span>software wallets</div>
<div class="card">Beginners start with an app</div>
</div>

---

###### How we rate

# 100 points, rules set before testing

<div class="cards lg">
<div class="card"><span class="big">35</span>Usability</div>
<div class="card"><span class="big">20</span>Networks & coins</div>
<div class="card"><span class="big">25</span>Fees</div>
<div class="card"><span class="big">20</span>Support</div>
</div>

> Every point traces to an observation or a dated source.

---

###### The pilot

# 3 wallets × 2 platforms

<div class="cards lg">
<div class="card">Coinbase Wallet</div>
<div class="card">MetaMask</div>
<div class="card">Phantom</div>
</div>

<span class="small">iPhone (Luka) · Chrome (Uygar) — same tester per platform</span>

---

###### Results

# The six scorecards

<!-- score.py:compact:start -->
| Wallet | Platform | Points | Rating (÷10) | Coverage |
|---|---|---:|---:|---:|
| Coinbase Wallet | Mobile app | 48.75 of 97 | 5.0 | 75% |
| Coinbase Wallet | Chrome extension | 48.75 of 100 | 4.9 | 58% |
| MetaMask | Mobile app | 62.75 of 100 | 6.3 | 72% |
| MetaMask | Chrome extension | 74.25 of 100 | 7.4 | 92% |
| Phantom | Mobile app | 51 of 97 | 5.3 | 85% |
| Phantom | Chrome extension | 58.5 of 97 | 6.0 | 94% |
<!-- score.py:compact:end -->

> Read score and coverage together.

---

###### What we found

# Three findings

<div class="cards lg">
<div class="card">Backup: from enforced + quiz to none at all</div>
<div class="card">Same wallet, different platform, different features</div>
<div class="card">Wallets that look like trading apps</div>
</div>

---

###### For LIGHT UP

# Ready to reuse

<div class="cards lg">
<div class="card">Matrix</div>
<div class="card">Log form</div>
<div class="card">score.py</div>
<div class="card">Facts with source + date</div>
</div>

<span class="small">Limits: empty wallets, clock-time estimates, one run each → next pilot adds a small balance and Android.</span>

---

<!-- _class: meme -->
<!-- _paginate: false -->
<!-- _footer: '' -->

<div class="memebox"><img src="img/closing.webp" alt="Closing picture"><div class="cover">CLAUDE</div></div>
