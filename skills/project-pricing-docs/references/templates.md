# Templates

Remove sections that don't apply instead of filling them with padding. Text in `<angle brackets>` is for you to replace.

## Contents
1. Quotation (client)
2. Options (client)
3. Change request (client)
4. Quote comparison (buyer)
5. Decision note (internal)

## 1. Quotation

```markdown
# Quotation: <project>
Prepared for: <client> | Prepared by: <business> | Date: YYYY-MM-DD | Valid until: YYYY-MM-DD | Ref: <number>

**Price: <currency amount>, <plus VAT of … / tax not included / no VAT charged>**
<One or two sentences: what they will have at the end and what it changes for them.>

## The problem we are solving
<In the client's words, with their figures>

## What you get
| # | Deliverable | What it does for you | Price |
|---|---|---|---:|
| F1 | | | |
| | **Total before tax** | | **** |

## Not included

## What it costs to run
| Service | Estimated monthly cost | Paid by | Paid to |
|---|---:|---|---|

Estimated first-year budget, build and running costs together: <amount>. Running costs rise with usage.

## Expected return
<Cautious and expected cases, payback for each, and whose figures they use. These are estimates.>

## Timeline
| Stage | Finished when | Target |
|---|---|---|

## Payment
| When | Share | Amount |
|---|---:|---:|

## How changes work
New requests are priced and agreed in writing before work starts. Swaps of similar size are free while the original item is unbuilt.

## What we need from you
<Content, access, one person who can decide, feedback within N working days>

## Ownership and support
<Who owns code, data and accounts, and from when. Length and limits of the free fix period. Support after that.>

## Assumptions
<Anything that changes the price if untrue>

## Next step
<One clear action>
```

## 2. Options

Use two or three genuine options that differ in scope, not the same work at different prices. Say which you recommend and why.

```markdown
# Options for <project>

| | First version | Recommended | Full system |
|---|---|---|---|
| Best if | | | |
| Includes | F1, F2 | F1–F5 | F1–F9 |
| Leaves out | | | |
| Price | | | |
| Monthly running cost | | | |
| Time | | | |

**Our recommendation:** <which, and why, for this client>

**Moving up later:** <what carries over, and what would be redone>
```

## 3. Change request

```markdown
# Change request <NN>: <title>
Project: | Date: | Requested by: | Against: quotation <ref>

**Request:** <what was asked for>
**Why it is outside the agreed scope:** <point to the feature or exclusion>
**Effect on price:** <amount, or none>
**Effect on dates:** <new date, or none>
**Effect on running costs:** <amount, or none>
**If we don't do it:** <consequence>

Approved by: ____________ Date: ____________
Work starts after approval.
```

## 4. Quote comparison

Mark what a quotation doesn't mention as "not stated". Silence isn't a no, but it is a question to ask.

```markdown
# Quote comparison: <project>

**Short answer:** <which looks strongest, and what to settle before signing>

| | <Supplier A> | <Supplier B> | <Supplier C> |
|---|---|---|---|
| Price, and tax treatment | | | |
| Features covered (F1…) | | | |
| Technical approach | | | |
| Security and testing | | | |
| Documentation and training | | | |
| Who owns code, data, accounts | | | |
| Running costs | | | |
| Support after launch | | | |
| Payment terms | | | |
| First-year total | | | |

## Why the prices differ
## Questions for each supplier
## Concerns
```

## 5. Decision note (internal)

```markdown
# Decision note: <project>
> INTERNAL. Do not send to the client.

**Price chosen:** <amount> | **Calculated price:** <amount> | **Margin:** <%>
**Lowest price we would accept for this scope, and why:**
**Charging model and why:**
**Assumptions that matter most:** <and what each would do to the price>
**What we would cut first if asked for less:**
**Decided by / date:**
```
