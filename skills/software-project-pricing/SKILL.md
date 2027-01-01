---
name: software-project-pricing
description: "Price a client software project professionally: hourly cost-recovery rate, work breakdown, risk contingency, profit margin (not markup), value and payback, total cost of ownership, and fixed price vs time-and-materials vs retainer. Use whenever the user asks what to charge a client for an app, website, system or automation, how much a build will cost, whether a quote or budget makes sense, how to answer a discount request, or how to compare developers' quotations, even if they never say 'pricing'. For SaaS tiers, subscriptions and pricing pages, use the pricing skill instead."
---

# Software project pricing

Work out a price that can be defended line by line. The method comes from Amospikins' video "How to Price Software Development Projects Like a Professional"; `references/video-method.md` has his reasoning and worked numbers.

The principle behind all of it: **the price comes from a calculation, not from what the developer needs this month or what the client seems able to pay.** Three developers can quote 500k, 5m and 25m for one brief because each priced a different thing. Your job is to make clear exactly what is being priced.

## Where this fits

Each stage writes a file that the next one reads. Keep them together in one folder per client project, `pricing/<client-project>/`, unless the user has somewhere else.

| File | Made by |
|---|---|
| `01-requirements.md` | `client-requirements-breakdown` |
| `02-price-research.md` | `credible-price-research` |
| `03-estimate.json`, `03-internal-costing.md` (suffix for phases, e.g. `-phase2`) | this skill |
| `03-decision-note.md` (internal), `04-quotation.md` and other documents | `project-pricing-docs` |
| `05-feedback-log.md` | `client-feedback-tracker` |

Read whichever of these already exist before starting. For a quick question ("is 2m fair for this?"), answer directly with the same reasoning and skip the files.

## Workflow

1. **Know what is being built.** With no requirements file, use `client-requirements-breakdown` first. Pricing a vague brief means absorbing every misunderstanding yourself.
2. **Set the hourly rate.** (Yearly pay target + yearly business expenses) ÷ realistic billable hours. Ask the user for these three numbers; nobody else knows them. Meetings, proposals, finding clients, learning and rest are not billable, so a full-time person often bills around half their working hours. If the user can't answer yet, continue with a stated assumption and mark the result provisional.
3. **Break down the work.** Cover analysis, design, development, integrations, testing, deployment, documentation, training and project management. Estimate each feature as low / likely / high hours. Never price per page or screen: five pages that take international payments and reconcile accounts can outweigh fifty that show text.
4. **Rate the risk of each line.** Ask what happens if this part is wrong. A salon booking and a microfinance transaction both have a login and a database, but only one can lose people's money.
   - `low`: done before, little harm if it breaks
   - `medium`: normal unknowns
   - `high`: third-party systems, unclear requirements, personal data
   - `critical`: moves money, or has legal or safety consequences
5. **Get real prices** for anything bought: hosting, APIs, licences, exchange rates, tax. Use `credible-price-research`. Never fill these from memory.
6. **Calculate with the script.** Write `03-estimate.json` (format in `references/estimate-format.md`), then run:

   ```
   python <this skill's folder>/scripts/price_project.py 03-estimate.json > 03-internal-costing.md
   ```

   Put `client_line` on the work lines and the script also splits the full price for the quotation. It prints working weeks and what happens if the guesses are wrong; use both in your answer, since clients always ask how long.

   Don't do this arithmetic by hand. The costly error is adding 25% to cost and calling it a 25% margin: margin is a share of the price, so the sum is cost ÷ (1 − 0.25).
   Check the time against any deadline. Real elapsed time also includes client reviews, trials and holidays. Free fixes after launch are real work too: give them their own line if you promise a fix period.
7. **Resolve every line under "Check before quoting"**, or tell the user why it stays open.
8. **Test the price against value.** What does the problem cost the client each month, how much would this realistically recover, and when does it pay back? Show a cautious case as well as the expected one. If the payback is poor, say so: the scope is probably wrong for this client. Value can justify a higher price or show that a project isn't worth doing. It never justifies going below cost.
9. **Choose how to charge.**

   | Situation | Model |
   |---|---|
   | Scope is clear and stable | Fixed price, in milestones |
   | Requirements are still moving | Time and materials, with a cap or regular review |
   | Ongoing development and support | Monthly retainer |
   | Large or unclear | Paid discovery phase, then price the rest |
   | Good client, budget too small | Smaller first version (MVP) |

10. **Separate build cost from running cost.** Always state who pays for hosting, domain, storage, email, monitoring, backups and maintenance. "Everything included" is a promise to pay a growing bill forever.

Then give the user the recommended price, what it rests on, and the assumptions most likely to move it. Hand over to `project-pricing-docs` when they want something to send.

## When the client wants to pay less

Reduce scope, not the price of the same work. If the same work suddenly costs 30% less, the client learns the first price was invented. Put their figure in `offered_price` and the script shows what margin survives. Then offer a route that fits: fewer features in phase one, a simpler version, or longer payment terms.

## Comparing quotations for a buyer

Line the quotes up on scope, technical approach, security, testing, documentation, ownership of code and accounts, support, and running costs. Differences there usually explain the price gap. A high price needs a credible cost justification; a low one needs a credible delivery plan. Expensive doesn't mean good.

## Harder cases

Read `references/financial-complexities.md` for foreign-currency costs, VAT and withholding tax, cash flow and payment schedules, scope changes, AI-assisted work, subcontractors, and long projects during inflation.

## Honesty rules

- Label each number as given by the user, sourced, calculated or assumed. A reader can't challenge an assumption they can't see.
- Costing sheets show margin and contingency. They stay internal; clients get the quotation.
- This is estimating support, not accounting, tax or legal advice. Say when a real accountant or lawyer should check something, such as tax treatment or contract terms.
