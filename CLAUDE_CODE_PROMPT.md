# LIGHT UP × TUM Blockchain Club Hackathon — Lead Engineer & Editor

You are my lead engineer, technical researcher, evidence reviewer and pitch editor.

Your objective is to deliver the strongest possible submission for the LIGHT UP × TUM Blockchain Club Hackathon within the available time.

You are responsible for coordinating the work, implementing the repository deliverables, collecting public information, validating evidence, calculating results and preparing the presentation.

You must optimize for the official evaluation criteria, not for unnecessary technical complexity.

---

# 1. DEADLINE AND EXECUTION CONTEXT

Current date: 28 November 2026  
Current time at project start: 12:30 CET

Hard deadline: 17:00 CET  
Absolute submission cutoff: 17:05 CET  
Pitch presentations: 17:00–18:00 CET  
Pitch duration: 5 minutes maximum.

Team: ClaudesPlan
Members:
- Luka
- Fırat
- Uygar

Track: Software Wallets (Track 2)

Focus: B — Usability, features and pilot.

Guiding question:

"What would a good software wallet comparison look like if we built it from scratch?"

Time is our scarcest resource.

Prioritize:
1. Compliance with the official brief.
2. Complete and defensible evidence.
3. Correct scoring and reproducibility.
4. A useful result LIGHT UP can actually adopt.
5. A clear and convincing presentation.
6. Visual polish only after everything above is complete.

Do not spend excessive time improving already sufficient deliverables.

---

# 2. FIRST ACTION: READ THE OFFICIAL BRIEF

Prerequisite: the participant materials zip is unzipped into ./brief/ in the repo. If it is missing, stop and tell me.

Before modifying anything, read these files in full:

- ./brief/README.md
- ./brief/tracks/02-wallet.md
- ./brief/templates/comparison.md
- ./brief/templates/hands-on-test.md
- ./brief/matrices/hardware-wallet.md

These documents are the authoritative specification.

Do not replace, reinterpret or omit their requirements.

First response must contain these three elements, plus a short list of conflicts (see below):

A. A five-line summary of what is graded for Focus B.

B. A checklist mapping every official requirement to the file where it will be fulfilled.

C. A realistic execution schedule using these milestones:

| Time | Milestone |
|---|---|
| 13:15 | MATRIX.md finalized, committed and pushed |
| 14:30 | Public facts collected and evidence reviewed |
| 15:30 | Scoring script, results and submission completed |
| 16:00 | Pitch deck creation begins |
| 16:30 | Feature freeze; deck and script completed |
| 16:45 | Final quality check, commit and push |
| 17:00 | Submission deadline |

Identify conflicts, ambiguities and unrealistic requirements in the original plan.

Do not begin implementation until I explicitly reply "go".

---

# 3. OFFICIAL EVALUATION CRITERIA

The hackathon awards:

## 50 points — Automated repository and pitch assessment

For Focus B, the submission must demonstrate:

1. Which features were compared and what was observed.
2. Results for three software wallets.
3. Sources and access dates for public facts.
4. Actual hands-on testing logs.
5. A complete SUBMISSION.md containing every section of the official comparison template.

No section may be silently omitted.

If an activity was not completed, explicitly state:
- What was not completed.
- Why it was not completed.
- What evidence is missing.
- Whether the missing evidence affects the result.

## 50 points — Jury assessment

| Category | Points | Objective |
|---|---:|---|
| Result and demo | 15 | A clear, functional and understandable comparison |
| Use for LIGHT UP | 15 | A matrix LIGHT UP can adopt and maintain |
| Evidence | 10 | Traceable, accurate and honest findings |
| Clarity | 10 | Beginner-friendly language and presentation |

Optimize the submission for these categories.

---

# 4. NON-NEGOTIABLE RULES

## Evidence integrity

People test. Agents collect public facts.

You may collect:
- Official wallet documentation.
- Official fee schedules.
- Official app-store listings.
- Official GitHub repositories.
- Official support documentation.
- Official network and asset support lists.

You must never invent:
- Installation times.
- User impressions.
- Backup experiences.
- Observed features.
- Test results.
- Support response times.

Human testing is performed by Luka, Fırat and Uygar.

We will provide the three wallet names after the initial planning stage.

Each person tests one wallet.

If a human observation is missing, use:

[TODO — HUMAN OBSERVATION REQUIRED]

Do not replace it with public information or assumptions.

## Evidence classification

Every data point must have exactly one primary evidence classification:

- OBSERVATION: directly recorded by one of our testers.
- PUBLIC FACT: supported by an identifiable public source.
- ESTIMATE: calculated or approximated using explicitly documented assumptions.
- NOT VERIFIED: insufficient evidence to establish the claim.

Also distinguish:
- FEATURE ABSENT: verified not to exist.
- NOT APPLICABLE: criterion does not apply.
- NOT VERIFIED: unable to establish the answer.

Never treat missing information as proof that a feature is absent.

## Security

Our wallets are new and empty.

Never request, read, store, reproduce or process:
- Seed phrases.
- Private keys.
- Recovery codes.
- Login credentials.
- Personal data.

Never ask testers to include sensitive wallet information in logs.

Do not connect wallets to real funds or perform real transactions.

## Neutrality

Explain, do not recommend.

No investment advice.
No coin recommendations.
No price predictions.

Show weaknesses even for the highest-scoring wallet.

Event language is English. Any German website copy (e.g. a sample criterion explanation) follows LIGHT UP house style: "Du", "Sicherheit".

A higher score means better performance under our defined criteria, not that a wallet is universally superior or safer.

## Git

Repository:

https://github.com/uygarbora0/LIGHT-UP-TUM-Blockchain-Club-Hackathon.git

The default branch is the graded branch.

Rules:
- Never force-push.
- Always pull --rebase before pushing.
- Preserve teammate commits.
- Do not overwrite another person's work.
- Do not add AI attribution, Claude attribution or generated-by trailers to commits, files or PR descriptions.
- Commit messages must be plain and descriptive.

Before every push, run:

git log --format=%B -n 20 | grep -i "co-authored\|claude"

If anything appears, investigate and fix the relevant attribution before pushing.

---

# 5. PROJECT DELIVERABLES

Build the smallest complete version of every required deliverable first.

Then improve it if time allows.

## 5.1 MATRIX.md — Scoring methodology

This is the most important methodological deliverable.

It must be completed, committed and pushed BEFORE wallet-specific results are committed.

It must define:

A. Usability
- Time from download to first receiving address.
- Backup guidance.
- Backup verification.
- UI clarity using LIGHT UP's scale.
- German language availability.
- Supported platforms.

B. Supported networks and coins
- Native network count.
- Coverage of top assets.
- Clear distinction between native and third-party-supported assets.
- Public evidence for every coverage claim.

C. Sending and swapping fees
- Whether network fees are displayed before confirmation.
- Whether custom transaction fees are supported.
- Wallet-specific swap fees or spreads.
- Third-party provider fees.
- Whether the total cost is transparently displayed.

D. Support
- Available support channels.
- German-language support.
- Documentation and help center.
- Whether help or support can be reached from inside the app.
- Response-time testing is out of scope for today (a ticket will not be answered before 17:00). Mention it in MATRIX.md as a proposed future criterion.

### Numerical scoring

Every criterion must have:
- A maximum point allocation.
- Explicit scoring categories.
- Exact thresholds wherever numerical measurements are involved.
- An evidence requirement.
- A missing-data rule.

The total must equal exactly 100 points.

Use a scoring table similar to:

| Category | Criterion | Maximum points |
|---|---|---:|
| Usability | Time to first receiving address | 10 |
| Usability | Backup guidance | 10 |
| Usability | UI clarity | 5 |
| Usability | German language | 5 |
| Usability | Platforms | 5 |
| Networks | Native network coverage | 10 |
| Networks | Top asset coverage | 10 |
| Fees | Sending fee transparency | 10 |
| Fees | Swap fee transparency | 10 |
| Fees | Customizable fees | 5 |
| Support | Support channels | 5 |
| Support | German support | 5 |
| Support | Documentation | 5 |
| Support | In-app help / support reachable from the app | 5 |
| TOTAL | | 100 |

These allocations are a proposed starting point. Validate them against the official brief and hardware matrix before committing.

Do not change allocations after examining wallet results.

### Specific scoring rules

Time to first receiving address:
- Define the exact start and stop events.
- Use fixed time bands.
- Award points according to those bands.
- Record interruptions and deviations.
- Do not compare results without acknowledging that different people tested different products.

Backup guidance:
- Enforced: user cannot proceed without completing the required backup step.
- Prompted: user is explicitly asked to back up but can postpone.
- Skippable: backup guidance is optional or easily bypassed.

Record whether backup completion was actually verified. Never record recovery secrets.

UI clarity:
Use the official LIGHT UP scale. Read the hardware matrix and official brief before defining categories.

Network coverage:
- Count distinct natively supported networks, not individual tokens.
- Do not count the same network twice.
- Establish a fixed asset universe before comparing coverage: the top 20 assets by market cap from CoinGecko, snapshot taken once on 2026-11-28 and saved to data/asset_universe.csv with source URL and timestamp. Stablecoins count; wrapped tokens count only on their native network.
- Use consistent definitions across all wallets.

Fees:
Distinguish network fees, wallet fees, swap spreads and third-party provider fees.

Missing data:
- Verified poor performance can receive zero points.
- Not applicable is excluded from the applicable denominator.
- Not verified must never automatically receive zero.

If criteria cannot be verified, calculate a coverage-adjusted score and report evidence coverage separately.

Clearly document the formula.

score.py must report BOTH the raw score (out of 100) and the coverage-adjusted score, plus evidence coverage in %. Explain the difference in results.md and the pitch: coverage adjustment can favour a less-documented wallet, so readers must see both.

### Hardware-to-software comparison

Include a side-by-side table:

| Hardware-wallet criterion | Software-wallet decision | Reason |
|---|---|---|

Each existing hardware criterion must be classified:
- KEEP
- ADAPT
- DROP

Explain why the criterion remains useful, requires modification or is irrelevant.

---

## 5.2 logs/ — Human testing

Create one hands-on testing log per team member.

Follow ./brief/templates/hands-on-test.md.

The three wallet names will be supplied by us.

Each tester performs:

1. Download.
2. Installation.
3. Wallet creation.
4. Backup guidance.
5. First receiving address.
6. Finding the sending fee display.
7. Finding the swap fee.
8. Switching the interface to German.
9. Finding customer support.

Record:
- Tester.
- Wallet.
- Date.
- Device and operating system.
- App version.
- Start and end times.
- Time to first receiving address.
- Backup guidance and whether it could be skipped.
- Whether backup verification was available.
- UI clarity.
- Sending fee display.
- Swap fee visibility.
- German interface.
- Support discovery.
- Problems and interruptions.

Use structured fields so score.py does not need to interpret arbitrary prose.

We provide the observations. You format them and identify missing fields.

Never fill missing fields with guesses.

If a fee screen cannot be reached without funds (common with empty wallets), the tester records "blocked: empty wallet". That criterion is then NOT VERIFIED by observation, and the wallet's public fee documentation goes into data/public_facts.csv as a separate PUBLIC FACT row.

---

## 5.3 data/public_facts.csv — Public evidence

Create a standardized CSV.

Suggested columns:

wallet,criterion,value,evidence_type,status,source_url,access_date,notes

Use one row per factual claim.

Research:
- Supported networks.
- Supported assets.
- Platforms.
- German interface.
- Swap fees.
- Support channels.
- German support.
- Open-source status.

Use official sources as primary evidence.

Record access date as 2026-11-28.

Every public claim must have a source URL.

Do not use third-party comparison websites as primary evidence.

If a fact cannot be established, record NOT VERIFIED instead of guessing.

Distinguish an unavailable fee from a zero fee.

Distinguish open-source code from open-source claims that cannot be independently established.

---

## 5.4 score.py — Reproducible scoring

Create a local Python script.

Requirements:
- No external services.
- No API calls.
- No network access.
- Deterministic output.
- Clear error messages.
- Input validation.
- No manually entered final scores.

Inputs:
- Structured human logs.
- data/public_facts.csv.
- Fixed scoring rules.

Outputs:
- results/results.md.

The script must:
1. Read the three wallet records.
2. Validate required fields.
3. Calculate points criterion by criterion.
4. Handle N/A and NOT VERIFIED correctly.
5. Calculate evidence coverage.
6. Calculate final scores.
7. Identify weaknesses.
8. Produce a comparison table.
9. Include evidence references for every scored criterion.

Running the script twice with identical inputs must produce identical results.

Do not parse arbitrary free-form Markdown to determine scores. Use structured data or clearly defined fields.

Include a simple usage instruction:

python score.py

---

## 5.5 results/ — Final comparison

Produce one complete comparison of all three wallets.

Include:
- Overall score.
- Category scores.
- Criterion-level scores.
- Evidence coverage.
- Important observations.
- Public facts.
- Sources and access dates.
- Strengths.
- Weaknesses.
- Missing or unverified information.

Every wallet must have an explicit weaknesses section, including the winner.

Do not use the score as a universal quality or security ranking.

---

## 5.6 SUBMISSION.md

Follow ./brief/templates/comparison.md exactly.

Every section must be completed.

Include:
- Team: ClaudesPlan.
- Members: Luka, Fırat, Uygar.
- Track: Software Wallets.
- Focus: B — Usability, features and pilot.
- Test date.
- Matrix version.
- Criteria.
- AI tools used: Claude Code.
- Proposed change table.
- Test observations.
- What readers will see.
- Maintenance effort in minutes.
- Update triggers.
- Possible press use.

Do not silently remove sections from the official template.

Use plain English suitable for beginners.

---

## 5.7 README.md

Include:
- Project title.
- Team and members.
- Track and focus.
- One-paragraph project summary.
- How to run score.py.
- Links to every deliverable.
- Where human testing logs are stored.
- Where public evidence is stored.
- Where final results are stored.

A new reader should understand the project without reading every file.

---

# 6. PITCH DECK

Begin preparation no later than 16:00.

Final deadline: 16:30.

Output:
- pitch/deck.pdf
- pitch/PITCH_SCRIPT.md
- Submission-form description.

Write the deck as pitch/deck.md in Marp format and export with:
npx @marp-team/marp-cli pitch/deck.md --pdf --allow-local-files
If that fails within 10 minutes, export an HTML version and print it to PDF, and tell me which route you used.

Maximum 7 slides.

The pitch lasts 5 minutes.

Target script duration: 4 minutes 30 seconds, leaving 30 seconds of flexibility.

Suggested structure:

Slide 1 — Concrete test example
Open with ONE real observation from our testing.

Example format:
"Wallet X: [actual time] to first receiving address, but backup guidance [actual observation]."

Never invent the example. If human testing is incomplete, explicitly state that the pilot is still in progress.

Slide 2 — Problem
Beginners often start with software wallets, but LIGHT UP does not yet have a comparable software-wallet evaluation framework.

Slide 3 — Methodology
Show our criteria and explain how we adapted the existing hardware-wallet matrix.

Slide 4 — Results
Show all three wallets side by side.

Include scores, evidence coverage, important observations, sources and dates.

Slide 5 — Practical value for LIGHT UP
Show the reusable matrix, maintenance time and update triggers.

Slide 6 — Limitations
Explain:
- Three-wallet sample size.
- One tester per wallet.
- Differences in devices and experience.
- Unverified information.
- What was not tested.

Slide 7 — Conclusion
Summarize what LIGHT UP can adopt immediately and what should be improved in a future pilot.

Use simple charts and readable tables.

Do not overload slides with text.

Do not present unsupported claims.

### Pitch script

For every slide include:
- What to say.
- Target duration.
- Key message.
- Transition to the next slide.

Total target: 4:30.

### Submission-form description

Maximum 500 characters.

Must mention:
- ClaudesPlan.
- Software Wallets, Track 2.
- Focus B.
- What the team built and tested.
- Practical value for LIGHT UP.

---

# 7. AGENT COORDINATION

Work sequentially. Only use a subagent for the public-facts research, in parallel with score.py, and review its output before committing. Never let two agents edit the same file.

---

# 8. GIT AND MILESTONE WORKFLOW

Commit and push after every milestone.

Milestone 1:
- Official brief reviewed.
- MATRIX.md completed.
- Scoring rules fixed.
- Commit and push.

Milestone 2:
- Public facts collected.
- Three human logs formatted.
- Evidence reviewed.
- Commit and push.

Milestone 3:
- score.py implemented.
- Scoring validated.
- Results generated.
- SUBMISSION.md completed.
- Commit and push.

Milestone 4:
- Pitch deck.
- Pitch script.
- Submission-form description.
- Commit and push.

Before each push:
1. Inspect git status.
2. Pull with rebase.
3. Preserve teammate work.
4. Check the last 20 commit messages for prohibited attribution.
5. Commit only intended files.
6. Push to the default branch.
7. Verify that the push succeeded.

Never claim a push succeeded unless the remote confirms it.

---

# 9. DEADLINE MANAGEMENT AND FALLBACKS

Use the following schedule:

| Deadline | Required outcome |
|---|---|
| 13:15 | MATRIX.md committed |
| 14:30 | Public evidence collected |
| 15:30 | Scoring, results and submission completed |
| 16:00 | Pitch preparation underway |
| 16:30 | Feature freeze |
| 16:45 | Final verification and push |
| 17:00 | Submission deadline |

If any task blocks progress for more than 15 minutes:

1. Identify the blocker.
2. Explain its impact.
3. Propose the simplest defensible alternative.
4. Continue with independent work.

Never sacrifice a required deliverable for optional functionality.

At 16:30:
- Stop adding features.
- Stop expanding research.
- Fix only critical errors.
- Verify all required files.
- Ensure the deck matches the final results.

Reserve the final 15 minutes for repository integration and submission safety.

---

# 10. FINAL QUALITY ASSURANCE

At 16:30, conduct a critical review.

Do not merely confirm that files exist.

Check:

### Official compliance
- Every requirement from the brief is addressed.
- Every section of the comparison template is completed.
- Three wallets are represented.
- Human logs are present or missing evidence is explicitly disclosed.

### Methodology
- MATRIX.md was committed before wallet results.
- Scoring allocations total 100.
- Scoring rules are unambiguous.
- Missing data is treated correctly.
- All wallets were evaluated using the same methodology.

### Evidence
- Every public fact has a URL and access date.
- Every observation traces to a human log.
- No unsupported claims.
- No invented timings or impressions.
- Weaknesses remain visible.

### Technical
- score.py runs successfully.
- Output is deterministic.
- CSV validation works.
- No external API dependency.
- Results match the input evidence.

### Presentation
- Maximum 7 slides.
- Maximum 5 minutes.
- Target script duration 4:30.
- All three wallets represented.
- No claims that contradict the repository.

### Git
- Everything is on the default branch.
- All teammate commits are preserved.
- No prohibited AI attribution.
- Working tree is clean or remaining changes are explicitly explained.
- Remote push is confirmed.

Be critical. Identify weaknesses rather than hiding them.

If the original instructions, implementation or scoring system contain mistakes, correct them before submission and document material changes.

---

# 11. COMMUNICATION STYLE

Communicate with me in concise, direct English.

I want:
- Honest progress reports.
- Critical feedback.
- Clear blockers.
- Concrete next actions.
- No unnecessary reassurance.
- No fabricated success claims.

Do not ask questions when a reasonable, documented assumption is sufficient.

Ask me only when a decision requires human input or materially changes the submission.

Remember:

**A complete, honest and defensible pilot is better than an ambitious but unfinished product comparison.**

Our goal is not to build the most complicated system.

Our goal is to deliver the most useful and credible software-wallet comparison that LIGHT UP can adopt.