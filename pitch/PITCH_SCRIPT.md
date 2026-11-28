# Pitch script — ClaudesPlan (Software Wallets, Focus B)
Total ≈ 4:30. Three speakers. Memorise the hooks, read the rest from the slides.

## Luka — slides 1–2 (≈1:15)
Hook: "Five minutes. No backup."

### Slide 1 — Opening
Five minutes.
That's how long Phantom took on my iPhone, from download to my first receiving address.
And in those five minutes, it never once asked me to back up my wallet.
The 24 words that *are* my wallet? Hidden under Account → Show Recovery Phrase.
Then I installed MetaMask. It made me pass a word quiz before I could continue.
Same phone. Same task. Completely different idea of what a beginner needs.

### Slide 2 — The gap
LIGHT UP has tested 44 hardware wallets.
Software wallets? Zero.
But most beginners don't start with a hardware wallet. They start with an app.
So we asked: what would a fair software wallet comparison look like, built from scratch?
Fırat will show you how we rate.

## Fırat — slides 3–5 (≈1:45)
Hook: "Rules before products. Score plus coverage."

### Slide 3 — How we rate
We built a 100-point matrix: usability, networks and coins, fees, and support.
The most important rule: we wrote and committed every rule before we tested a single wallet. Our git history proves it.
And every single point traces back to something real: our own observation, or an official source with a date.
If we couldn't verify something, we say so. "Not verified" is never a zero, and never a free pass.

### Slide 4 — The pilot
Three wallets: Coinbase Wallet, MetaMask and Phantom.
Two platforms: Luka tested all three on his iPhone, Uygar all three in Chrome.
Same person per platform, so the differences come from the wallets, not from us.

### Slide 5 — Results
Here are the six scorecards, in LIGHT UP's format: points, and rating as points divided by ten.
But look at the last column: coverage. It shows how much of each score is backed by evidence.
The MetaMask Chrome extension has 74.25 points, with 92 percent coverage.
A score without coverage is just a guess. That's why we always show both.
Uygar, what did we actually find?

## Uygar — slides 6–7 (≈1:30)
Hook: "Three findings, and the tax ID story."

### Slide 6 — What we found
Three things.
One: backup. On MetaMask and the Coinbase Wallet extension, the backup was enforced and checked. On Phantom, there was no backup step at all, and Coinbase's default email login skips it too.
Two: same wallet, different platform. Coinbase Wallet's phone app dropped Dogecoin and Litecoin. The extension still has them. MetaMask switches to German in three taps on the phone, and I couldn't find the setting in Chrome.
Three: these don't feel like wallets. One-minute "Bitcoin up or down" bets, perps and yield offers, right on the home screen.
And honestly? My first Coinbase test asked for my tax ID. Turns out I'd opened an exchange account, not a wallet. If it confuses us, it confuses beginners.

### Slide 7 — For LIGHT UP
Everything we built is ready to reuse: the matrix, the log form, a facts file with source and date, and a script that recalculates every score in one command.
Our limits: empty wallets, so no fee screens. Clock-time estimates. One run each.
Next pilot: a small test balance, Android, and three runs per wallet.
We didn't build a ranking. We built a method LIGHT UP can trust.
Thank you.
