<img src="graphics/header.svg" width="100%" alt="Noah Emery. I build AI tools. AI engineering intern at Alltech, and founder.">

I find a problem, build the tool that fixes it, and stay with it until people rely on it. I'm an AI engineering intern at Alltech, studying artificial intelligence at the University of Kentucky (class of 2028). Before that, I founded and ran a detailing business.

**[Try the invoice agent](https://ubyzut2sh2c3kslsv3ww6uzkx40pycol.lambda-url.us-east-2.on.aws)** · **[LinkedIn](https://www.linkedin.com/in/noah-o-emery)** · **[Daily AI digest](https://github.com/noahemery/ai-news-digest)**

## Selected Work

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="graphics/label-system-dark.svg"><img src="graphics/label-system-light.svg" width="400" alt="Label Verification System, live at Alltech. Checks every label against its batch card. 2,000+ labels checked a day, 30+ mismatches caught."></picture>
<a href="https://ubyzut2sh2c3kslsv3ww6uzkx40pycol.lambda-url.us-east-2.on.aws"><picture><source media="(prefers-color-scheme: dark)" srcset="graphics/invoice-agent-dark.svg"><img src="graphics/invoice-agent-light.svg" width="400" alt="Invoice Approval Agent, live demo. Reads invoices and matches them to orders. Tested code, not AI, makes the final call. 0 of 20 attack invoices paid, $0.0027 to check one invoice."></picture></a>
<picture><source media="(prefers-color-scheme: dark)" srcset="graphics/drawing-reader-dark.svg"><img src="graphics/drawing-reader-light.svg" width="400" alt="Drawing Reader, Alltech. Pulls instrument tags out of engineering drawings that exist only as images. 93% right on confident tags, $0.08 a drawing, down from $0.23."></picture>
<a href="https://github.com/noahemery/full-credit-ky"><picture><source media="(prefers-color-scheme: dark)" srcset="graphics/full-credit-dark.svg"><img src="graphics/full-credit-light.svg" width="400" alt="Full Credit, won its category. Shows Kentucky teachers what their pension is worth, and what changes if they leave. 123 checks on the math, 1 file that works offline."></picture></a>
</p>

<details>
<summary><b>How the label system works</b></summary>
<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="graphics/label-steps-dark.svg"><img src="graphics/label-steps-light.svg" width="100%" alt="An operator signs in with an RFID badge, scans the QR code on the batch card, and scans each label. The system compares them on the spot. Behind it: history locked by row-level security in PostgreSQL, SQLite that keeps scans when the network drops, and kiosks that update from GitHub after every test passes."></picture>

</details>

## More I've Built

**Agents**

- **Cost Agent**: checks new capital requests against about 1,000 past ones and flags missing line items. *Alltech, in progress*
- **Agent Fleet**: a job queue in Rust that hands coding tasks to AI agents while I'm away from my PC. Each result gets its own branch for me to review.

**Models**

- **Invoice Reader**: a small open model (Qwen3.5 2B) I fine-tuned on my own GPU, to see how close it could get to Claude.

**Apps and Data**

- **[Daily AI Digest](https://github.com/noahemery/ai-news-digest)**: how I keep up with AI. It pulls new models, repos, papers and news from 19 sources and publishes itself every day.
- **Portfolio Engine**: turns an investor's preferences into ETF portfolios it can explain. I'm the AI engineer on a team of six. *In progress*
- **Scan to Stop**: a wake-up alarm that only stops when I scan a code across the room.

## GitHub Activity

<picture><source media="(prefers-color-scheme: dark)" srcset="graphics/activity-dark.svg"><img src="graphics/activity-light.svg" width="100%" alt="My GitHub contributions over the last year, redrawn every day."></picture>

## Beyond the Code

- **Founder**: ran Kudos Detailing from 2023 to 2025, from pricing and scheduling to the client relationships.
- **Competitor**: four hackathons, plus AI startup competitions.
- **Next**: running a much bigger team of AI agents that build, test and review each other's work.

<sub>Full Credit was built with Noah Crider. The invoice agent runs on made-up companies and simulated payments, and its demo allows 10 checks a day across all visitors. Projects without a link are private.</sub>
