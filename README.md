# Project Finance Skills

[![Tests](https://github.com/Alabsgold/project-finance-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/Alabsgold/project-finance-skills/actions/workflows/tests.yml)
[GPL-3.0](LICENSE) · Python 3.10+ · Codex · Claude Code

Turn a software brief into a defensible quote. Break work into features, check supplier prices, estimate delivery time and see what a counteroffer does to your margin. The calculator also runs offline with just Python's standard library.

> **A client wants a dashboard and CSV export for $4,500. Should I accept?**

In the [sample estimate](skills/software-project-pricing/examples/dashboard.json), the dashboard takes 60 hours and the export takes 20. At $50 per hour, with 20% contingency and a 20% target margin, the options look like this.

| Scope | Price before tax | Profit if the reserve is spent | Margin |
|---|---:|---:|---:|
| Dashboard and export | $6,000 | $1,200 | 20% |
| Both at the client's offer | $4,500 | −$300 | −6.7% |
| Dashboard only | $4,500 | $900 | 20% |

The dashboard alone fits the budget. At 20 billable hours a week, allow 3 to 3.6 working weeks before client review. These fictional figures assume the client covers hosting.

## Try the calculator

Run from a terminal with Git and Python 3.10 or newer. Use python3 or py in place of python if needed.

~~~sh
git clone https://github.com/Alabsgold/project-finance-skills.git
cd project-finance-skills
python skills/software-project-pricing/scripts/price_project.py skills/software-project-pricing/examples/dashboard.json
~~~

This prints a **private** Markdown report. Add `--json` for machine-readable results. Remove the export line and the `quoted_price` field from a copy to model the smaller scope. See the [input guide](skills/software-project-pricing/references/estimate-format.md) for milestone payments, taxes, foreign currencies, running costs and payback. A [second example](skills/software-project-pricing/examples/video-example.json) covers an NGN project with recurring expenses.

## Install the assistant

Choose the command for your app from the repository root. Installation is per user across local projects.

| App | Install | Verify |
|---|---|---|
| Codex | `python install.py --target codex` | `python install.py --target codex --check` |
| Claude Code | `python install.py --target claude` | `python install.py --target claude --check` |

The installer copies five skills and the appropriate agent into `~/.codex` or `~/.claude`. Codex also gets a workflow skill and respects `CODEX_HOME`. A check writes nothing. A conflicting file stops installation before copying. To update, review the differences and back up affected folders outside the skills directory before replacing them. Start a fresh session after installation.

**Automatic routing in Codex** is optional. Merge [this short rule](docs/codex-routing.md) into your user-level `~/.codex/AGENTS.md` or the equivalent under `CODEX_HOME`. The installer leaves your instructions untouched. The rule directs relevant tasks to the finance workflow and skips ordinary coding. Remove the rule to undo it.

Ask naturally with routing enabled, or explicitly request the project-finance-expert agent. In Codex, select `$project-finance-expert` from the skills menu.

> Read the brief and the existing code. Identify what still needs building, give me a smaller first release and a full estimate, then draft a client quote. Keep my internal figures private.

Start with the brief, currency, expected delivery date and known costs. Supply your hourly cost or annual pay, operating expenses and realistic yearly billable hours. Include target margin, weekly capacity and vendor quotes when available. Missing information should stay visible as open questions or assumptions.

## Choose a task

| Ask | Skill | Typical output |
|---|---|---|
| What did the client actually request? | [Requirements](skills/client-requirements-breakdown/SKILL.md) | Numbered features, acceptance criteria, exclusions |
| What will each vendor charge at our volume? | [Research](skills/credible-price-research/SKILL.md) | Prices, sources, dates and gaps |
| Can we afford this discount? | [Pricing](skills/software-project-pricing/SKILL.md) | Private estimate, schedule and downside cases |
| What can I send the client? | [Documents](skills/project-pricing-docs/SKILL.md) | Quote, scope options or change request |
| Is this a fix or extra work? | [Feedback](skills/client-feedback-tracker/SKILL.md) | Decision log and draft reply |

## Review before sharing

Keep client work in `pricing/` under the active project. This repository ignores that folder. Check the ignore rules in every other repository before committing. Estimate JSON, internal costing and decision notes can reveal pay, expenses and profit. Review client drafts independently and verify the source and date of external prices. Research requires access to current sources. Consult a qualified professional for tax or contract decisions.

The calculator divides cost including contingency by one minus the target margin. The sample uses $4,800 ÷ 0.8 = $6,000. An offered price is a scenario. Only `quoted_price` changes the payment schedule. The [method notes](skills/software-project-pricing/references/video-method.md) credit [Amospikins The Tech Prophet](https://www.youtube.com/watch?v=k4_LM0HTJI8) and identify extensions to the original example.

## Participate

Read [Contributing](CONTRIBUTING.md) for local tests, future work and how to propose changes. Follow [Security](SECURITY.md) for private reports. Distributed under the [GNU General Public License v3.0](LICENSE).
