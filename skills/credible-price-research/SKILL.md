---
name: credible-price-research
description: "Find current, sourced prices and rates for costing a project: hosting, APIs, payment-gateway fees, SMS, email, domains, licences, hardware, contractor and developer rates, exchange rates, VAT and withholding tax. Records the source, date and reliability of each figure. Use whenever a quotation, budget or estimate depends on a real-world price, or the user asks what something costs, whether a price is fair, or wants prices verified, rather than answering from memory."
---

# Credible price research

A quotation is only as good as the prices inside it. Prices in your memory are old and can't be checked, so look each one up and record where it came from.

## Steps

1. **List what needs a price.** Take it from `01-requirements.md` if it exists: services, licences, hardware, outside help, exchange rate, tax. For each, note the quantity that drives the cost (messages a month, users, storage). A unit price without a quantity is not a cost.
2. **Go to the strongest source available:**

   | Grade | Source |
   |---|---|
   | A | Written quote to the user, or the seller's own live pricing page; for tax, the tax authority or the law itself; for exchange rates, the central bank or the user's own bank (the rate they really pay beats the official one) |
   | B | Official documentation or an authorised reseller |
   | C | Recent survey with a stated method, or several independent listings that agree |
   | D | Blog, forum, or a single listing |

   Open the page and read the price there. A search snippet can be outdated or belong to another plan, so it doesn't count as having checked. If a page is blocked, try the seller's documentation, a reseller or a direct competitor; if only the snippet remains, grade it D, label it "not read on the page", and ask the user to open the link. Don't use D alone for anything that noticeably moves the total.
3. **Read the small print.** Billing period, minimums, setup fees, free-tier limits, overage, tax included or not, region, and introductory prices that rise on renewal.
4. **Cross-check what matters.** For the few items that make up most of the cost, and for all market rates, find a second independent source. Two articles repeating one original are a single source. If sources disagree, show both and explain your choice.
5. **Convert currency openly.** Keep the original amount, the rate, its source and date.
6. **Work out the monthly cost** at expected use and at heavier use, because running costs grow with success.
7. **Admit gaps.** If no reliable price exists, write "not found", say what you tried, and name who to ask for a quote. Never fill the gap with a plausible number.

**Market rates** for developers or whole projects vary enormously by country, experience and scope. Report a range with where and who it covers. Use it to sanity-check a calculated price, never to replace the calculation.

**Tax** figures need the country, the effective date and who they apply to. Laws change, so check that the page describes the rules in force today. Flag that an accountant should confirm how they apply to the user.

Don't sign up, request quotes, enter contact details or contact sellers on the user's behalf without asking. Don't put the client's name or private details into searches.

## Output

Save as `02-price-research.md` in the project's pricing folder.

```markdown
# Price research: <project>
Checked: YYYY-MM-DD | Recheck before: YYYY-MM-DD

## Summary
<Main findings, and anything that could change the price noticeably>

## Prices
| # | Item | Listed price | Quantity | Cost in <currency> | Source | Checked | Grade |
|---|---|---|---|---|---|---|---|
| P1 | | | | | [name](URL) | YYYY-MM-DD | A |

## Exchange and tax rates
| Rate | Value | Applies to | Source | Effective / checked |
|---|---|---|---|---|

## Conflicts and how they were settled

## Not found
| Item | What was tried | Who to ask |
|---|---|---|
```

Set the recheck date by how fast things move: days for exchange rates in a volatile currency, about a month for service prices.

Copy the source and date into the `source` fields of `03-estimate.json`; the calculator warns about anything unsourced. Next: `software-project-pricing`.
