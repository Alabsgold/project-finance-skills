---
name: client-feedback-tracker
description: "Record and act on client feedback about a quotation or project in progress: log what was said, sort it into clarification, in-scope fix, scope change, price objection or approval, check it against the agreed scope, and work out the effect on price and dates. Also reviews finished projects by comparing estimated with actual hours. Use whenever the user shares a client's reply, revision list, complaint, discount request or 'small change', or wants to learn from how a project went."
---

# Client feedback tracker

Feedback arrives scattered across chats and calls, and mixes fixes with new work. Sort it so that nothing is lost and nothing is built for free by accident.

## Steps

1. **Read the agreed position**: `01-requirements.md`, `04-quotation.md` and the existing log. If nothing was agreed in writing, say so; that is the first thing to fix.
2. **Split the message into single points.** One client message often holds five.
3. **Keep the client's words** in a short quote, then your reading of it. If it can be read two ways, ask instead of choosing the convenient one.
4. **Classify each point:**

   | Type | Test | Action |
   |---|---|---|
   | Clarification | They need to understand something | Answer; fix the document if it was unclear |
   | Fix | It doesn't do what the agreed feature says | Correct it at no charge |
   | Scope change | It's outside the agreed features, or changes one | Price it, then a change request |
   | Swap | New item replaces an unbuilt one of similar size | Agree in writing, no charge |
   | Price objection | They want to pay less | Re-scope; see below |
   | Approval | They accept something | Record who, what and when |

   Be fair both ways. If the scope was ambiguous, a reasonable client's reading usually deserves the benefit of the doubt. Charging for your own unclear wording costs more in trust than it earns.
5. **Work out the effect.** For scope changes, use `software-project-pricing` with the same rate, contingency and margin. Add up the small ones: ten "tiny" changes can be a week.
6. **Update the log**, then draft one reply that answers every point, leads with what is agreed, and ends with the decisions you need. Save it as `05-reply-draft.md`. The user sends it.
7. **Carry changes back** into the requirements and raise their version number, so that the documents don't disagree.

**Before anything is signed**, a change doesn't need a change request: once the client chooses, issue a revised quotation with a new version number. Keep the version they already have. Change requests are for after agreement.

**Price objections.** Find out which it is: budget, unclear value, a cheaper quote, or habit. Each needs a different answer: a smaller first version, a clearer value case, a like-for-like comparison, or simply holding the price. Don't lower the price for the same scope unless the user decides to, knowing what margin is left.

## Output

Save as `05-feedback-log.md`. Add to it; don't rewrite earlier entries, because it is the record both sides may rely on.

```markdown
# Feedback log: <project>

| # | Date | From and where | They said | Type | Feature | Effect on price / dates | Status | Decision, by whom |
|---|---|---|---|---|---|---|---|---|
| 1 | YYYY-MM-DD | | "" | | F2 | | Open | |

## Waiting on the client
## Waiting on us
```

Statuses: Open, Waiting for client, Approved, Done, Declined.

## After the project

Compare estimated with actual, and save it as `07-project-review.md`:

```markdown
# Project review: <project>
> INTERNAL

| Feature | Estimated hours | Actual hours | Difference | Why |
|---|---:|---:|---:|---|

**Price charged / actual cost / actual margin:**
**Unpaid extra work given away:**
**What to estimate differently next time:**
```

Use real recorded hours. If none were kept, say the actuals are remembered, not measured. When pricing a new project, look for earlier reviews in the other `pricing/` folders: the user's own history is better evidence than any general rule.
