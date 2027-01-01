---
name: project-pricing-docs
description: "Write the documents around a priced client project: quotation or proposal, scope of work, cost breakdown, MVP and phase options, change request, quote comparison, and plain-language explanations of a price. Use whenever the user wants something to send a client about cost or scope, asks for a quote, proposal, estimate document, statement of work or price justification, or needs a pricing decision written up, even if they only say 'write it up for the client'."
---

# Project pricing documents

Write documents a busy business owner can understand and agree to. They decide on three things: what they get, what they pay, and what happens next.

## Before writing

Read the files in the project's pricing folder: `01-requirements.md`, `02-price-research.md`, `03-internal-costing.md` and `05-feedback-log.md`. Take every figure from there. If there is no calculated price yet, use `software-project-pricing` first, because a well-formatted guess is still a guess.

Confirm you know the business name and contact details to show, the payment terms, and how long the offer stands. Leave a visible `[TO CONFIRM: …]` for anything missing. Never invent names, registration numbers, past clients, guarantees or dates.

## Internal and client documents are separate

Client documents must not contain hourly cost, contingency, margin, profit, or notes about the client's budget. Showing them turns a conversation about value into one about your profit.

- Divide the full price across deliverables so the lines add up to it. The costing sheet's "Price split for the quotation" does this. Don't list "contingency" or "profit" as a line.
- If asked what the price covers, explain the work and responsibility honestly. Never deny having a margin or invent a cost to hide it.
- Before handing over a client document, search it for: contingency, margin, markup, profit, internal, cost-recovery, risk-adjusted. Also check the file properties if exporting to Word or PDF.

## Choosing the document

If the budget is too small but one smaller version is clearly right, quote that version and describe phase 2 inside the quotation. Use Options only when the choice is really open.

Templates are in `references/templates.md`. Read the one you need.

| Need | Template | Save as |
|---|---|---|
| Send a price | Quotation | `04-quotation.md` |
| Client should choose between scopes | Options | `04-options.md` |
| A request outside the agreed scope | Change request | `06-change-request-NN.md` |
| Buyer comparing developers | Quote comparison | `quote-comparison.md` |
| Record how a price was reached | Decision note (internal) | `03-decision-note.md` |

Write Markdown by default. If the user wants Word, PDF or a spreadsheet, produce it with the matching skill (`docx`, `pdf`, `xlsx`).

## Writing for clients

- Put the price and what it delivers on the first page.
- Describe results before technology: "Staff see every delivery on one screen", then the stack only if it matters to them.
- Explain any technical term the first time.
- State running costs in their own section, with who pays and to whom.
- Show value with the client's own figures, and include the cautious case. Say "estimated", never "guaranteed".
- Refer to features by number (F1, F2) so both sides can check later requests.
- Keep it short. A small job needs about a page; a larger one should still put price, scope and payment first, with the rest after.

## Final check

- Line items add up to the total; milestones add up to the total; tax is stated as included or added.
- Every feature in the price is in the scope, and every exclusion from the requirements appears.
- Currency, exchange rate if used, and validity date are present.
- Nothing internal remains.
- Contract terms are marked for legal review if the project is large or the terms are unusual.

Give the user the document to review and send. Don't send it yourself unless they ask you to.
