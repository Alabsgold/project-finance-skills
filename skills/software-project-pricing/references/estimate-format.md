# estimate.json format

Percentages are fractions: 25% is `0.25`. Unknown field names are rejected, so typos can't silently change a price. `../examples/video-example.json` is a full working file.

```json
{
  "project": "Clinic booking system",
  "currency": "NGN",
  "rate": { "annual_compensation": 0, "annual_expenses": 0, "billable_hours": 0 },
  "work": [
    { "item": "Booking calendar", "low": 20, "likely": 30, "high": 55, "risk": "medium", "client_line": "F1 Booking" },
    { "item": "Card payments", "hours": 40, "risk": "critical", "client_line": "F2 Payments" },
    { "item": "Brand design (contractor)", "cost": 0, "risk": "low", "source": "Contractor quote, YYYY-MM-DD" }
  ],
  "other_costs": [
    { "item": "Test devices", "cost": 0, "source": "URL or quote, date" }
  ],
  "target_margin": 0.25,
  "operating_monthly": [
    { "item": "Hosting", "cost": 0, "currency": "USD", "source": "URL, date" }
  ],
  "fx": { "USD": { "rate": 1, "source": "Replace this example rate with a verified rate and URL", "date": "YYYY-MM-DD" } },
  "tax": { "vat_rate": 0, "withholding_rate": 0, "source": "URL, date" },
  "value": { "monthly_loss": 0, "recovery": { "cautious": 0, "expected": 0 }, "source": "Client's records" },
  "milestones": [
    { "name": "Signed agreement", "share": 0.4 },
    { "name": "Working version approved", "share": 0.4 },
    { "name": "Launch and handover", "share": 0.2 }
  ]
}
```

The zeros are blanks to fill, not suggested values.

## Phases, options and monthly services

One file prices one thing. For more, add a suffix to both files: `03-estimate-phase2.json` and `03-internal-costing-phase2.md`. The file without a suffix is always the one being quoted.

## Fields

| Field | Required | Notes |
|---|---|---|
| `project`, `currency`, `work`, `target_margin` | yes | `currency` is what the client is quoted in |
| `rate` | if any line uses hours without its own `rate` | In the quoting currency |
| line `cost`, or `hours`, or `low`+`likely`+`high` | exactly one | Three points become (low + 4 × likely + high) ÷ 6 |
| line `rate` | no | For a person with a different hourly cost |
| line `risk` | no | `low`, `medium` (default), `high`, `critical` |
| line `currency` | no | Needs a matching `fx` entry |
| `fx.<code>.rate` | with foreign costs | Units of the quoting currency per 1 foreign unit |
| `contingency_rate` | no | Overrides the risk-based contingency with one flat rate |
| `quoted_price` | no | The price you will quote, usually the calculated one rounded. Tax, value, milestones and the split use it |
| `offered_price` | no | A price the client proposed. Shown only as a what-if; to accept it, make it `quoted_price` |
| `hours_per_week` | no | Hours available for this job, for the time estimate. Default: `billable_hours` ÷ 52 |
| line `client_line` | no | Name of the quotation line this cost belongs to. Lines without one (project management, say) are spread over the others |
| `operating_monthly` line `optional` | no | `true` lists it but keeps it out of totals and payback, such as a support plan |
| `value.recovery` | with `value` | Share of the monthly loss the software removes, one entry per case. There is no standard figure: base it on which causes of the loss the features touch, say why, and compare it with the break-even share the script prints |
| `milestones` | no | Shares must add up to exactly 1 |

Don't pad hours *and* add contingency for the same worry. Three-point hours cover normal variation in known work; contingency covers what nobody has thought of yet.

Put each cost in one place. Contractor hours inside your own `annual_expenses` as well as a `work` line are counted twice.

## Rounding and offers

The calculator keeps decimal precision for the target price. Set a positive quoted_price at your currency's payment precision before issuing a quote. The report displays up to two decimal places. Client lines and payment milestones distribute residual cents by largest remainder. For currencies with a different minor unit, reconcile the final amounts in that currency before sending. JSON numbers are intended for reporting and can lose precision on export.

The sensitivity table models additional work with the same contingency at the quoted price. To test a counteroffer across those scenarios, run a separate estimate using the offer as quoted_price. Keep the original estimate unchanged.
