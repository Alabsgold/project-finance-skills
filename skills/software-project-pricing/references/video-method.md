# The video's method

Source: Amospikins The Tech Prophet, "How to Price Software Development Projects Like a Professional", https://www.youtube.com/watch?v=k4_LM0HTJI8 (9:21). Summarised from the spoken transcript; the slides were not checked. Amounts are in naira and are the presenter's illustrations, not market rates.

## Contents
1. Size of interface is not complexity (1:05)
2. Real cost of doing business (1:42)
3. Breakdown and risk (3:00)
4. Building the quotation (4:09)
5. Value (5:48)
6. Total cost of ownership (6:51)
7. Charging models (7:38)
8. Advice for buyers (8:20)
9. Where this skill goes further

## 1. Size of interface is not complexity (1:05)
Five pages can hide international payments, loan applications and reconciliation: months of work. Fifty simple pages can need far less. The interface is only the visible part, so don't charge by page count.

## 2. Real cost of doing business (1:42)
Working alone from a bedroom still has costs: internet, electricity, equipment, subscriptions (AI tools included), training, administration.

- Pay target 9m + expenses 3m = 12m to recover each year
- 1,000 realistic billable hours
- 12m ÷ 1,000 = **12,000 per hour**

This is a cost-recovery rate, before extra profit and tax. It is not the selling price.

## 3. Breakdown and risk (3:00)
Use a work breakdown structure: analysis, design, development, integrations, testing, deployment, documentation, project management. Estimate effort per feature or component, then weigh complexity and risk.

A salon booking app and a microfinance bank app share a login, dashboard and database. If the bank's app duplicates transactions, the consequences are of another order. Generating code quickly with AI doesn't shrink the project to three days either: someone still verifies, tests, secures and maintains it. Estimate the whole engineering responsibility, not typing time.

## 4. Building the quotation (4:09)

| Line | Amount |
|---|---:|
| UI/UX | 600,000 |
| Front end and back end | 3,600,000 |
| Testing | 750,000 |
| Project management | 450,000 |
| Deployment, documentation, training | 300,000 |
| Other expenses | 300,000 |
| **Estimated cost** | **6,000,000** |
| Contingency, 15% | 900,000 |
| **Risk-adjusted cost** | **6,900,000** |
| Price at 25% margin: 6.9m ÷ 0.75 | **9,200,000** |
| Profit | 2,300,000 |

Adding 25% to cost gives 8,625,000. That is a 25% markup but only a 20% margin, and it loses 575,000. Revenue isn't profit, and markup isn't margin. All before tax.

`../examples/video-example.json` reproduces this table.

## 5. Value (5:48)
A logistics company loses 2m a month to manual operations. The software costs 500k a month to run, so if it removes the whole loss the net benefit is 1.5m a month, 18m a year. At 9.2m, simple payback is just over 6 months. The conversation moves from "a dashboard" to "an improvement in your operations".

His caution matters as much as the sum: the estimates must come from credible information, and must consider uncertainty and alternative solutions.

## 6. Total cost of ownership (6:51)
After launch someone pays for hosting, domain, storage, email, monitoring and backups. At 500k a month that is 6m a year, so the first-year budget is 9.2m + 6m = **15.2m**, and it grows with usage. Always separate development fees from running costs.

## 7. Charging models (7:38)
Fixed price for clearly defined work, time and materials for evolving requirements, a monthly retainer for continuous work. Split complicated projects into phases. If the client can't afford the full system, propose a smaller MVP: negotiate the scope rather than pretending the same work suddenly costs less.

## 8. Advice for buyers (8:20)
Expensive isn't automatically good. Two quotes may not describe the same thing, so compare scope, technical approach, security, documentation and ownership. A higher price needs a credible justification; a lower price needs a credible delivery plan.

## 9. Where this skill goes further
These additions are not from the video. Say so if the user asks.

- Contingency set by each line's risk level. The video uses a flat 15%; set `contingency_rate` to 0.15 to match it.
- Low / likely / high estimates.
- Cautious and expected value cases, because full recovery of a loss is rare.
- Foreign currency, tax, cash flow and change requests (`financial-complexities.md`).
