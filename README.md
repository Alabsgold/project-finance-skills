# Project finance skills

A Claude Code agent and five skills that take a client's message to a priced, sourced and documented quotation for a software project.

| Piece | What it does |
|---|---|
| `project-finance-expert` (agent) | Runs the whole job from client message to quotation |
| `software-project-pricing` | Hourly rate, work breakdown, risk, margin, value and running costs, with a calculator |
| `client-requirements-breakdown` | Turns a client's message into features, risks and questions |
| `credible-price-research` | Finds real prices, with source, date and reliability grade |
| `project-pricing-docs` | Quotations, options, change requests and quote comparisons |
| `client-feedback-tracker` | Logs replies and separates free fixes from paid extras |

## Install

Copy both folders into your Claude Code folder, then start a new session. This replaces any existing skills or agent with the same names.

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude" | Out-Null
Copy-Item skills, agents "$HOME\.claude" -Recurse -Force
```

Mac or Linux:

```bash
mkdir -p ~/.claude && cp -R skills agents ~/.claude/
```

The calculator needs Python 3 and nothing else.

## Use

Paste the client's message and say:

> Use the project-finance-expert agent to price this. I want to earn … a year, my yearly expenses are …, I can bill … hours a year, and I want a …% profit margin.

Files for each client go in `pricing/<client-project>/`. Costing sheets show your margin, so never send them to a client. This repo ignores `pricing/` for the same reason.

## Calculator

```bash
python skills/software-project-pricing/scripts/price_project.py skills/software-project-pricing/examples/video-example.json
```

Run the tests:

```bash
cd skills/software-project-pricing/scripts
python -m unittest test_price_project
```

The contingency is an average of each part's risk rate, weighted by cost. Set `contingency_rate` in an estimate to override it.

## Credit and limits

The pricing method is based on "[How to Price Software Development Projects Like a Professional](https://www.youtube.com/watch?v=k4_LM0HTJI8)" by Amospikins The Tech Prophet. Additions that aren't from the video are listed in `skills/software-project-pricing/references/video-method.md`.

This is estimating support, not accounting, tax or legal advice.
