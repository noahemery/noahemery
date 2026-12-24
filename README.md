<picture><source media="(prefers-color-scheme: dark)" srcset="graphics/header-dark.svg"><img src="graphics/header-light.svg" width="100%" alt="AI engineer and founder. Agents, MCP, evals, vision and fine-tuning."></picture>

<p align="center"><a href="https://ubyzut2sh2c3kslsv3ww6uzkx40pycol.lambda-url.us-east-2.on.aws"><b>Try the invoice agent</b></a> · <a href="https://www.linkedin.com/in/noah-o-emery"><b>LinkedIn</b></a> · <a href="https://github.com/noahemery/ai-news-digest"><b>Daily AI digest</b></a></p>

<h2></h2>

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

## Everything I've Built

- **Label Verification System**: checks every label against its batch card at Alltech, 2,000+ a day. *Live*
- **[Invoice Approval Agent](https://github.com/noahemery/invoice-approval-agent)**: reads invoices with Claude, matches them to orders and lets tested code decide what gets paid. Payments are simulated. [Open the demo](https://ubyzut2sh2c3kslsv3ww6uzkx40pycol.lambda-url.us-east-2.on.aws).
- **Drawing Reader**: pulls instrument tags out of engineering drawings that exist only as images. *Alltech*
- **[Full Credit](https://github.com/noahemery/full-credit-ky)**: shows Kentucky teachers what their pension is worth and what changes if they leave. Won its category.
- **Cost Agent**: checks new capital requests against about 1,000 past ones and flags missing line items. *Alltech, in progress*
- **Agent Fleet**: a job queue in Rust that hands coding tasks to AI agents while I'm away from my PC. Each result gets its own branch for me to review.
- **Fleet Project Mode**: give it a design doc and it plans the app, creates the repo and builds it one checked step at a time.
- **Switchboard**: a daily planner for students. Claude proposes the day, and code checks and repairs it before it shows up. *In progress*
- **Invoice Reader**: a separate experiment where I fine-tuned a small open model (Qwen3.5 2B) on my own GPU to see how close it could get to Claude. The live agent still uses Claude.
- **[Tire Force Predictor](https://github.com/noahemery/MLP-MF-FSAE-Tire-Model)**: tested whether a neural network could predict a new race tire from its size. It couldn't yet, and the write-up shows why.
- **[Tire Model Correction](https://github.com/noahemery/Development-Magic-Formula-Gaussian-Process---Lapsim)**: a Gaussian Process layered on the standard tire equations. It cut held-out error on the two side-force fits by 76% and 88%.
- **[Daily AI Digest](https://github.com/noahemery/ai-news-digest)**: how I keep up with AI. It pulls new models, repos, papers and news from 19 sources and publishes itself every day.
- **[Telemetry API](https://github.com/noahemery/telemetry-api)**: takes in race car sensor data, rejects impossible readings and summarizes each lap.
- **Portfolio Engine**: turns an investor's preferences into ETF portfolios it can explain. I'm the AI engineer on a team of six. *In progress*
- **[Scan to Stop](https://github.com/noahemery/Wake-up-app)**: a phone alarm that only stops after push-ups, counted by the camera, and a scan of something from the kitchen. [Open the app](https://noahemery.github.io/Wake-up-app/).

## Beyond the Code

- **Founder**: ran Kudos Detailing from 2023 to 2025, from pricing and scheduling to the client relationships.
- **Competitor**: four hackathons, plus AI startup competitions.
- **Next**: a small data center of my own, built to run AI.

