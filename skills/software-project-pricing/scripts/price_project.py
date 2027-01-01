#!/usr/bin/env python3
"""Turn a project estimate (JSON) into an internal costing sheet.

Usage:
    python price_project.py estimate.json            # Markdown sheet
    python price_project.py estimate.json --json     # machine-readable

The output shows cost, contingency and margin, so it is INTERNAL. Never send it
to a client. Input fields are documented in ../references/estimate-format.md.
Standard library only.
"""
import argparse
import json
import sys
from decimal import Decimal as D, InvalidOperation

RISK_RATES = {"low": D("0.10"), "medium": D("0.15"), "high": D("0.25"), "critical": D("0.35")}

TOP_KEYS = {"project", "currency", "rate", "work", "other_costs", "contingency_rate",
            "target_margin", "quoted_price", "offered_price", "hours_per_week", "tax", "fx", "operating_monthly",
            "value", "milestones"}
LINE_KEYS = {"item", "hours", "low", "likely", "high", "rate", "cost", "currency", "risk", "source"}
WORK_KEYS = LINE_KEYS | {"client_line"}
OPERATING_KEYS = LINE_KEYS | {"optional"}


class EstimateError(ValueError):
    """The estimate is incomplete or contradictory."""


def num(value, label, minimum=D(0)):
    try:
        n = D(str(value))
    except InvalidOperation:
        raise EstimateError(f"{label}: '{value}' is not a number")
    if not n.is_finite() or n < minimum:
        raise EstimateError(f"{label}: must be {minimum} or more, got {value}")
    return n


def fraction(value, label):
    n = num(value, label)
    if n >= 1:
        raise EstimateError(f"{label}: write percentages as fractions below 1 (25% is 0.25), got {value}")
    return n


def check_keys(obj, allowed, label):
    if not isinstance(obj, dict):
        raise EstimateError(f"{label}: expected an object")
    unknown = set(obj) - allowed
    if unknown:
        raise EstimateError(f"{label}: unknown field(s) {sorted(unknown)}; allowed: {sorted(allowed)}")


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise EstimateError(f"{label}: expected non-empty text")


def hourly_rate(rate):
    """Cost-recovery rate: what an hour must earn before any profit."""
    check_keys(rate, {"annual_compensation", "annual_expenses", "billable_hours"}, "rate")
    for key in ("annual_compensation", "annual_expenses", "billable_hours"):
        if key not in rate:
            raise EstimateError(f"rate.{key} is missing")
    hours = num(rate["billable_hours"], "rate.billable_hours")
    if hours == 0:
        raise EstimateError("rate.billable_hours must be above 0")
    return (num(rate["annual_compensation"], "rate.annual_compensation")
            + num(rate["annual_expenses"], "rate.annual_expenses")) / hours


def contingency_rate(cost_by_risk):
    """Return the contingency fraction for a project.

    cost_by_risk maps each risk level to the cost carrying it, for example
    {"low": 2000000, "critical": 500000}.
    """
    # Average of RISK_RATES weighted by cost. One critical part among easier work
    # is diluted; set contingency_rate in the estimate to override for a project.
    total = sum(cost_by_risk.values())
    if total == 0:
        return D(0)
    return sum(RISK_RATES[level] * cost for level, cost in cost_by_risk.items()) / total


def price_from_margin(cost, margin):
    """Margin is a share of the PRICE, so divide. cost * (1 + margin) is markup."""
    return cost / (1 - margin)


def convert(amount, currency, spec):
    home = spec["currency"]
    if currency in (None, home):
        return amount
    entry = spec.get("fx", {}).get(currency)
    if not entry or "rate" not in entry:
        raise EstimateError(f"fx.{currency}.rate is missing (how many {home} per 1 {currency})")
    return amount * num(entry["rate"], f"fx.{currency}.rate")


def cost_line(line, spec, default_rate, label, allowed=LINE_KEYS):
    check_keys(line, allowed, label)
    for field in ("item", "client_line", "currency", "risk"):
        if field in line:
            require_text(line[field], f"{label}.{field}")
    if not line.get("item"):
        raise EstimateError(f"{label}: 'item' is missing")
    label = f"{label} '{line['item']}'"
    points = [k for k in ("low", "likely", "high") if k in line]
    ways = ("cost" in line) + ("hours" in line) + bool(points)
    if ways != 1:
        raise EstimateError(f"{label}: give exactly one of cost, hours, or low/likely/high")
    hours = None
    if "cost" in line:
        if "rate" in line:
            raise EstimateError(f"{label}: rate is only valid with hours")
        amount = num(line["cost"], f"{label}.cost")
    else:
        if points:
            if len(points) != 3:
                raise EstimateError(f"{label}: low, likely and high are all needed")
            lo, mid, hi = (num(line[k], f"{label}.{k}") for k in ("low", "likely", "high"))
            if not lo <= mid <= hi:
                raise EstimateError(f"{label}: needs low <= likely <= high")
            hours = (lo + 4 * mid + hi) / 6
        else:
            hours = num(line["hours"], f"{label}.hours")
        if "rate" in line:
            rate = num(line["rate"], f"{label}.rate")
        elif default_rate is None:
            raise EstimateError(f"{label}: hours need a top-level 'rate' or a 'rate' on the line")
        elif line.get("currency") not in (None, spec["currency"]):
            raise EstimateError(f"{label}: a line in {line['currency']} needs its own 'rate' in {line['currency']}")
        else:
            rate = default_rate
        amount = hours * rate
    risk = line.get("risk", "medium")
    if risk not in RISK_RATES:
        raise EstimateError(f"{label}: risk must be one of {list(RISK_RATES)}")
    return {"item": line["item"], "hours": hours, "risk": risk, "source": line.get("source"),
            "client_line": line.get("client_line"), "optional": line.get("optional") is True,
            "own_rate": hours is not None and "rate" not in line,
            "cost": convert(amount, line.get("currency"), spec)}


def client_split(lines, charged):
    """Share the whole price across client-facing lines, in proportion to cost.

    Lines without a client_line (project management, say) are spread over the rest.
    Share residual cents by largest remainder to avoid negative lines.
    """
    groups = {}
    for l in lines:
        if l["client_line"]:
            groups[l["client_line"]] = groups.get(l["client_line"], D(0)) + l["cost"]
    visible = sum(groups.values())
    if not visible:
        return []
    amounts = allocate(charged, list(groups.values()))
    return [{"line": name, "price": amount} for name, amount in zip(groups, amounts)]


def allocate(total, weights):
    """Preserve the exact total, including any sub-cent residual for API users."""
    cents = int((total * 100).to_integral_value())
    weight_sum = sum(weights)
    exact = [cents * w / weight_sum for w in weights]
    units = [int(x) for x in exact]
    order = sorted(range(len(weights)), key=lambda i: exact[i] - units[i], reverse=True)
    for index in order[:cents - sum(units)]:
        units[index] += 1
    amounts = [D(n) / 100 for n in units]
    largest = max(range(len(weights)), key=units.__getitem__)
    amounts[largest] += total - sum(amounts)
    return amounts


def sensitivity(lines, cont_rate, cost, margin, charged):
    """What happens to margin, and to the price needed, when key guesses are wrong."""
    timed = sum((l["cost"] for l in lines if l["hours"] is not None), D(0))
    own = sum((l["cost"] for l in lines if l["own_rate"]), D(0))
    cases = []
    if timed:
        cases += [("Work takes 20% longer", timed * D("0.2")), ("Work takes 40% longer", timed * D("0.4"))]
    if own:
        cases.append(("20% fewer billable hours in the year", own * D("0.25")))
    return [{"case": name, "margin": (charged - cost - extra * (1 + cont_rate)) / charged,
             "price_needed": price_from_margin(cost + extra * (1 + cont_rate), margin)} for name, extra in cases]


def calculate(spec):
    check_keys(spec, TOP_KEYS, "estimate")
    for key in ("project", "currency", "work", "target_margin"):
        if key not in spec:
            raise EstimateError(f"'{key}' is missing")
    for field in ("project", "currency"):
        require_text(spec[field], field)
    for field in ("work", "other_costs", "operating_monthly", "milestones"):
        if field in spec and not isinstance(spec[field], list):
            raise EstimateError(f"{field}: expected an array")
    for line in spec.get("operating_monthly", []):
        check_keys(line, OPERATING_KEYS, "operating_monthly")
        if "optional" in line and not isinstance(line["optional"], bool):
            raise EstimateError("optional must be true or false")
    fx = spec.get("fx", {})
    if not isinstance(fx, dict):
        raise EstimateError("fx must be an object")
    for code, entry in fx.items():
        check_keys(entry, {"rate", "date", "source"}, f"fx.{code}")
        if "rate" not in entry or num(entry["rate"], f"fx.{code}.rate") <= 0:
            raise EstimateError(f"fx.{code}.rate must be positive")
    if not spec["work"]:
        raise EstimateError("'work' needs at least one line")

    rate = hourly_rate(spec["rate"]) if "rate" in spec else None
    work = [cost_line(l, spec, rate, "work", WORK_KEYS) for l in spec["work"]]
    other = [cost_line(l, spec, rate, "other_costs", WORK_KEYS) for l in spec.get("other_costs", [])]
    lines = work + other
    base = sum(l["cost"] for l in lines)
    if base == 0:
        raise EstimateError("the estimate adds up to 0")

    by_risk = {}
    for l in lines:
        by_risk[l["risk"]] = by_risk.get(l["risk"], D(0)) + l["cost"]
    if "contingency_rate" in spec:
        cont_rate = fraction(spec["contingency_rate"], "contingency_rate")
    else:
        cont_rate = D(contingency_rate(by_risk))
    contingency = base * cont_rate
    cost = base + contingency
    margin = fraction(spec["target_margin"], "target_margin")
    price = price_from_margin(cost, margin)

    out = {"project": spec["project"], "currency": spec["currency"], "hourly_rate": rate,
           "lines": lines, "base_cost": base, "contingency_rate": cont_rate,
           "contingency": contingency, "risk_adjusted_cost": cost, "target_margin": margin,
           "price": price, "profit": price - cost,
           "markup_mistake_price": cost * (1 + margin), "warnings": []}

    # Everything below is about what is actually charged.
    charged = price
    if "quoted_price" in spec:
        charged = num(spec["quoted_price"], "quoted_price")
        if charged == 0:
            raise EstimateError("quoted_price must be above 0")
        out["quoted"] = {"price": charged, "profit": charged - cost, "margin": (charged - cost) / charged}
        if out["quoted"]["margin"] < margin - D("0.01"):
            out["warnings"].append("The quoted price misses the target margin by more than one point.")

    # The client's offer is a what-if. To accept it, make it the quoted_price.
    if "offered_price" in spec:
        offer = num(spec["offered_price"], "offered_price")
        if offer == 0:
            raise EstimateError("offered_price must be above 0")
        out["offer"] = {"price": offer, "profit": offer - cost, "margin": (offer - cost) / offer}
        if offer < base:
            out["warnings"].append("The offered price is below base cost: a loss even if nothing goes wrong.")
        elif offer < cost:
            out["warnings"].append("The offered price only works if some of the contingency is never used.")
        elif offer < price:
            out["warnings"].append("The offered price misses the target margin. Cut scope to match, or accept it knowingly.")

    hours = sum((l["hours"] for l in lines if l["hours"] is not None), D(0))
    if hours:
        with_cont = hours * (1 + cont_rate)
        weekly = None
        if "hours_per_week" in spec:
            weekly = num(spec["hours_per_week"], "hours_per_week")
            if weekly == 0:
                raise EstimateError("hours_per_week must be above 0")
        elif "rate" in spec:
            weekly = num(spec["rate"]["billable_hours"], "rate.billable_hours") / 52
        out["time"] = {"hours": hours, "hours_with_contingency": with_cont, "hours_per_week": weekly,
                       "weeks": hours / weekly if weekly else None,
                       "weeks_with_contingency": with_cont / weekly if weekly else None}
    out["sensitivity"] = sensitivity(lines, cont_rate, cost, margin, charged)
    out["client_split"] = client_split(lines, charged)

    tax = spec.get("tax", {})
    check_keys(tax, {"vat_rate", "withholding_rate", "source"}, "tax")
    if tax:
        vat = charged * fraction(tax.get("vat_rate", 0), "tax.vat_rate")
        wht = charged * fraction(tax.get("withholding_rate", 0), "tax.withholding_rate")
        out["tax"] = {"vat": vat, "invoice_total": charged + vat, "withheld": wht,
                      "cash_received": charged + vat - wht}
        if not tax.get("source"):
            out["warnings"].append("Tax rates have no source. Confirm them before quoting.")

    opex = [cost_line({**l, "risk": "low"}, spec, rate, "operating_monthly", OPERATING_KEYS)
            for l in spec.get("operating_monthly", [])]
    monthly = sum((l["cost"] for l in opex if not l["optional"]), D(0))
    if opex:
        out["operating"] = {"lines": opex, "monthly": monthly, "annual": monthly * 12,
                            "first_year_total": charged + monthly * 12,
                            "three_year_total": charged + monthly * 36}
    else:
        out["warnings"].append("No operating costs listed. Tell the client who pays for hosting, domain, email and maintenance. (Ignore this when pricing a monthly service.)")

    if "value" in spec:
        value = spec["value"]
        check_keys(value, {"monthly_loss", "recovery", "source"}, "value")
        if not isinstance(value.get("recovery"), dict):
            raise EstimateError("value.recovery must be an object")
        if "monthly_loss" not in value or not value.get("recovery"):
            raise EstimateError("value needs monthly_loss and recovery, e.g. {\"cautious\": 0.4, \"expected\": 0.7}")
        loss = num(value["monthly_loss"], "value.monthly_loss")
        if loss == 0:
            raise EstimateError("value.monthly_loss must be above 0")
        out["value"] = []
        out["recovery_for_12_month_payback"] = (charged / 12 + monthly) / loss
        for name, share in value["recovery"].items():
            share = num(share, f"value.recovery.{name}")
            if share > 1:
                raise EstimateError(f"value.recovery.{name}: cannot recover more than 1 (100%) of the loss")
            net = loss * share - monthly
            out["value"].append({"case": name, "recovery": share, "net_monthly": net, "net_annual": net * 12,
                                 "payback_months": charged / net if net > 0 else None})
        if all(v["recovery"] == 1 for v in out["value"]):
            out["warnings"].append("The value case assumes the whole loss disappears. Add a cautious case.")
        if not value.get("source"):
            out["warnings"].append("The client's loss figure has no source. Get it from their records.")

    if "milestones" in spec:
        shares = []
        for m in spec["milestones"]:
            check_keys(m, {"name", "share"}, "milestones")
            if "name" not in m or "share" not in m:
                raise EstimateError("each milestone needs a name and a share")
            require_text(m["name"], "milestone name")
            shares.append(num(m["share"], f"milestone '{m['name']}'"))
        if sum(shares) != 1:
            raise EstimateError(f"milestone shares add up to {sum(shares)}, not 1")
        payments = allocate(charged, shares)
        out["milestones"] = [{"name": m["name"], "share": share, "amount": amount}
                             for m, share, amount in zip(spec["milestones"], shares, payments)]

    for code, entry in spec.get("fx", {}).items():
        if not entry.get("source") or not entry.get("date"):
            out["warnings"].append(f"The {code} exchange rate has no source or date.")
    unsourced = [l["item"] for l in other + opex if not l["source"]]
    if unsourced:
        out["warnings"].append("Prices with no source: " + ", ".join(unsourced))
    return out


def render(r):
    cur = r["currency"]

    def m(x):
        amount = f"{abs(x):,.2f}".removesuffix(".00")
        return f"{'-' if x < 0 else ''}{cur} {amount}"

    def p(x):
        return f"{x * 100:.1f}%"

    def cell(x):
        return str(x).replace("|", "\\|")

    o = [f"# Internal costing: {r['project']}", "", "> INTERNAL. Shows cost and margin. Do not send to the client.", ""]
    if r["hourly_rate"] is not None:
        o += [f"Cost-recovery rate: **{m(r['hourly_rate'])} per billable hour**", ""]
    o += ["| Item | Hours | Risk | Cost |", "|---|---:|---|---:|"]
    for l in r["lines"]:
        hours = f"{l['hours']:,.1f}" if l["hours"] is not None else "-"
        o.append(f"| {cell(l['item'])} | {hours} | {l['risk']} | {m(l['cost'])} |")
    o += ["", "| Price build-up | Amount |", "|---|---:|",
          f"| Base cost | {m(r['base_cost'])} |",
          f"| Contingency ({p(r['contingency_rate'])}) | {m(r['contingency'])} |",
          f"| Risk-adjusted cost | {m(r['risk_adjusted_cost'])} |",
          f"| Profit ({p(r['target_margin'])} margin) | {m(r['profit'])} |",
          f"| **Price before tax** | **{m(r['price'])}** |", "",
          f"Adding {p(r['target_margin'])} on top instead would give {m(r['markup_mistake_price'])}, "
          f"which is {m(r['price'] - r['markup_mistake_price'])} short.", ""]
    if "quoted" in r:
        q = r["quoted"]
        o += [f"**Quoted price: {m(q['price'])}**, a {p(q['margin'])} margin ({m(q['profit'])} profit). "
              "Everything below uses it.", ""]
    if "time" in r:
        t = r["time"]
        o += ["## Time", "", f"{t['hours']:,.0f} hours, or {t['hours_with_contingency']:,.0f} if the contingency is used."]
        if t["weeks"] is not None:
            o[-1] += (f" At {t['hours_per_week']:,.0f} hours a week that is **{t['weeks']:,.1f} to "
                      f"{t['weeks_with_contingency']:,.1f} working weeks**, before waiting on the client.")
        o.append("")
    if r["sensitivity"]:
        o += ["## If the guesses are wrong", "", "| Case | Margin left | Price needed for target |", "|---|---:|---:|"]
        o += [f"| {s['case']} | {p(s['margin'])} | {m(s['price_needed'])} |" for s in r["sensitivity"]] + [""]
    if r["client_split"]:
        o += ["## Price split for the quotation", "", "| Client line | Price |", "|---|---:|"]
        o += [f"| {cell(s['line'])} | {m(s['price'])} |" for s in r["client_split"]]
        o += [f"| **Total before tax** | **{m(sum(s['price'] for s in r['client_split']))}** |", ""]
    if "offer" in r:
        f = r["offer"]
        o += ["## If you accepted the client's offer", "",
              f"{m(f['price'])} leaves {m(f['profit'])} profit, a {p(f['margin'])} margin.", ""]
    if "tax" in r:
        t = r["tax"]
        o += ["## Tax and cash", "", "| | Amount |", "|---|---:|", f"| VAT added | {m(t['vat'])} |",
              f"| Invoice total | {m(t['invoice_total'])} |", f"| Withheld by client | {m(t['withheld'])} |",
              f"| Cash received (VAT still to remit) | {m(t['cash_received'])} |", ""]
    if "operating" in r:
        x = r["operating"]
        o += ["## Running costs", "", "| Item | Monthly |", "|---|---:|"]
        o += [f"| {cell(l['item'])} | {m(l['cost'])} |" for l in x["lines"] if not l["optional"]]
        o += [f"| {cell(l['item'])} (optional, not in total) | {m(l['cost'])} |" for l in x["lines"] if l["optional"]]
        o += [f"| **Total** | **{m(x['monthly'])}** |", "",
              f"First year including build: **{m(x['first_year_total'])}**. Three years: {m(x['three_year_total'])}.", ""]
    if "value" in r:
        o += ["## Value to the client", "", "| Case | Loss recovered | Net per month | Net per year | Payback |",
              "|---|---:|---:|---:|---:|"]
        for v in r["value"]:
            pay = f"{v['payback_months']:.1f} months" if v["payback_months"] is not None else "never"
            o.append(f"| {cell(v['case'])} | {p(v['recovery'])} | {m(v['net_monthly'])} | {m(v['net_annual'])} | {pay} |")
        o += ["", f"To pay back within 12 months it must recover {p(r['recovery_for_12_month_payback'])} of the loss.", ""]
    if "milestones" in r:
        o += ["## Payment schedule (before tax)", "", "| Milestone | Share | Amount |", "|---|---:|---:|"]
        o += [f"| {cell(s['name'])} | {p(s['share'])} | {m(s['amount'])} |" for s in r["milestones"]] + [""]
    if r["warnings"]:
        o += ["## Check before quoting", ""] + [f"- {w}" for w in r["warnings"]] + [""]
    return "\n".join(o)


def unique_fields(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise EstimateError(f"duplicate field: {key}")
        obj[key] = value
    return obj


def main():
    ap = argparse.ArgumentParser(description="Price a client software project.")
    ap.add_argument("estimate")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        with open(args.estimate, encoding="utf-8-sig") as fh:
            result = calculate(json.load(fh, parse_float=D, object_pairs_hook=unique_fields))
    except (OSError, ValueError, ArithmeticError) as e:
        sys.exit(f"Cannot price this estimate: {e}")
    print(json.dumps(result, indent=2, default=float, ensure_ascii=False) if args.json else render(result))


if __name__ == "__main__":
    main()
