<img src="graphics/header.svg" width="100%" alt="Noah Emery. I build AI tools that people use at work. Behind the text, speed traces from 14 autocross runs of the Formula Kentucky car, with the fastest run, 35.5 seconds, in yellow.">

I'm an AI engineering intern at Alltech and I study artificial intelligence at the University of Kentucky (B.S., minors in statistics and mathematics, May 2028). I take a tool from the first conversation with the people who need it through to daily use.

[LinkedIn](https://www.linkedin.com/in/noah-o-emery)

## At Alltech

The code is private. This is what I can share.

### Label Verification System · live

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="graphics/label-check-dark.svg">
  <img src="graphics/label-check-light.svg" width="100%" alt="An operator signs in with an RFID badge and scans the batch card and the label. A match is recorded and a mismatch is caught.">
</picture>

A kiosk app that replaced a paper log and a two-person visual check. It verifies more than 2,000 labels a day and has caught more than 30 mismatches since launch.

- **Keeps working offline.** Scans save to SQLite on the kiosk when the network drops.
- **History can't be altered.** Row-level security in PostgreSQL protects past scans.
- **Updates itself.** Kiosks update from GitHub only after automated tests pass.

Built with React, Supabase and PostgreSQL, SQLite, and GitHub Actions.

### Also at Alltech

- **P&ID tag extraction:** reads instrument tags from engineering drawings that exist only as images, using OCR and a vision model. It is 93% accurate on high-confidence tags, measured on held-out drawings. Comparing model tiers cut the cost per drawing from $0.23 to $0.08.
- **Cost estimating agent (in progress):** checks new capital requests against about 1,000 past ones to catch missing line items. Approval rules stay in code, so a retrieved document can't override them.

## Projects

### [Full Credit](https://github.com/noahemery/full-credit-ky)

<a href="https://github.com/noahemery/full-credit-ky"><img src="graphics/full-credit.png" width="100%" alt="Full Credit's first screen: a notebook cover beside an example teacher's pension of $3,342 a month, with a ruler to pick the age they stop teaching."></a>

Shows Kentucky teachers what their pension is worth, and what changes if they leave. It won the Savings and Investment category of the 2026 Kentucky PFM Challenge. Built with Noah Crider.

- **One HTML file.** It opens with a double-click, works offline, and sends nothing anywhere.
- **Checked on every pull request.** 123 checks on the math, plus tests in a real browser.

### [Telemetry API](https://github.com/noahemery/telemetry-api)

Takes the data logger export from our Formula SAE car, rejects impossible readings, and serves it by run. The lines at the top of this page come from it: 48,901 samples from one autocross day. Built with FastAPI, SQLAlchemy, and SQLite.

### [FSAE Tire Model](https://github.com/noahemery/MLP-MF-FSAE-Tire-Model)

Fits the standard tire force equations (Pacejka's Magic Formula) to rig data for six tires, for lap simulation. I also tested whether a neural network could predict a new tire from its size. On side grip, a model that ignored size did better, so the team's tool uses a separate fit for each tire. The core physics code is William Young's. Tire data: Calspan and the FSAE Tire Test Consortium.

## Building now

### Invoice Approval Agent

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="graphics/invoice-agent-dark.svg">
  <img src="graphics/invoice-agent-light.svg" width="100%" alt="The agent reads an invoice, matches it to the order and receipt, and checks the payment rules in plain code. It then pays in a simulated ledger or escalates to a person.">
</picture>

Matches invoices to purchase orders and receipts, pays under a set limit in a simulated ledger, and sends the rest to a person. The payment rules are plain code that a model can't change. It isn't deployed yet, and I'll publish scores once they're measured.

**Next:** a small open model, fine-tuned to turn messy invoice text into line items and compared with a frontier model on accuracy and cost.
