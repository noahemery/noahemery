<img src="graphics/header.svg" width="100%" alt="Noah Emery. I build AI tools. AI engineering intern at Alltech.">

I'm an AI engineering intern at Alltech, and I study artificial intelligence at the University of Kentucky (class of 2028). I find the problem, build the tool, and stay with it until it's live. Before AI, I started and ran a detailing business for two years.

[LinkedIn](https://www.linkedin.com/in/noah-o-emery)

<img src="graphics/tiles.svg" width="100%" alt="What I build and what I'm into: an agent fleet that runs AI coders on my PC, the Scan to Stop alarm, a drawing reader for P&ID tags, a cost agent that finds what's missing, a portfolio engine built with a six-person team, hackathons, a detailing business I ran, and morning runs.">

## Label Verification System

**Live at Alltech.** I built and deployed the system that checks every label in the label room. It replaced a paper log and a two-person check by eye.

<img src="graphics/label-system.svg" width="100%" alt="More than 2,000 labels verified a day and more than 30 mismatches caught since launch. An operator signs in with an RFID badge, scans the QR code on the batch card, and scans each label. The system compares them on the spot. Behind it: history locked by row-level security in PostgreSQL, SQLite that keeps scans when the network drops, and kiosks that update from GitHub after every test passes.">

Built with React, Supabase, PostgreSQL, SQLite, and GitHub Actions. The code belongs to Alltech, so it's private.

## More at Alltech

- **P&ID tag extraction:** reads instrument tags from engineering drawings that exist only as images. It is 93% accurate on high-confidence tags, measured on held-out drawings. Comparing models cut the cost per drawing from $0.23 to $0.08.
- **Cost estimating agent (in progress):** checks new capital requests against about 1,000 past ones to catch missing line items before a budget is approved.

## [Full Credit](https://github.com/noahemery/full-credit-ky)

**Won the Savings and Investment category of the 2026 Kentucky PFM Challenge.** It shows Kentucky teachers what their pension is worth, and what changes if they leave. Built with Noah Crider.

<a href="https://github.com/noahemery/full-credit-ky"><img src="graphics/full-credit.png" width="100%" alt="Full Credit's first screen: a notebook cover beside an example teacher's pension of $3,342 a month, with a ruler to pick the age they stop teaching."></a>

The whole app is one HTML file that works offline and sends nothing anywhere. 123 checks on the math, plus tests in a real browser, run on every pull request.

## Side Projects

- **Agent fleet:** a job queue, written in Rust, that puts my PC to work while I'm away. After 10 idle minutes it hands coding tasks to AI agents, and each result goes to its own branch for me to review.
- **Scan to Stop:** a wake-up alarm that only turns off when I scan a code I've put across the room.
- **Portfolio engine:** I'm the AI engineer on a six-person club team that turns an investor's preferences into ETF portfolios it can explain.

## How I Keep Up with AI

I built a [daily AI digest](https://github.com/noahemery/ai-news-digest) that pulls new models, repos, papers, and news from 19 sources, skips what I've already seen, and publishes itself through GitHub Actions. It has run since November 3, 2026.
