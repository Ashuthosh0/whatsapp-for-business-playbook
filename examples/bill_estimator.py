"""Forecast what Meta will charge for one month on the WhatsApp Business Platform.

    python bill_estimator.py               price an invented month
    python bill_estimator.py month.json    price yours

Your file can override anything in STANDARD. A misspelt key stops the script
instead of being ignored.

The built-in rates are press-reported India figures for 2026, in rupees and
without tax. Use the rate card for your own market, and fill in what your
provider adds per message.
Left out: volume tiers, the provider's plan fee and Meta Business Agent tokens.
"""
import json
import sys

KINDS = ("marketing", "utility", "authentication", "service")

STANDARD = {
    "currency": "INR",
    # Templates that were delivered:
    "marketing": 0,
    "utility": 0,
    "authentication": 0,
    # Free-form replies. List each business phone number separately:
    "service": [0],
    "rates": {"marketing": 0.8631, "utility": 0.115, "authentication": 0.115, "service": 0.115},
    "provider_markup": dict.fromkeys(KINDS, 0),
    "free_replies_per_number": 1000,
    "tax_percent": 18,
}


def price_month(month: dict) -> dict:
    """Do not count anything sent in a free entry point window, as Meta does not bill it."""
    misspelt = sorted(set(month) - set(STANDARD))
    if misspelt:
        raise ValueError(f"these keys are not known: {misspelt}")
    settings = {**STANDARD, **month}
    rates = {**STANDARD["rates"], **settings["rates"]}
    markup = {**STANDARD["provider_markup"], **settings["provider_markup"]}

    billable = {kind: settings[kind] for kind in KINDS if kind != "service"}
    # Take the allowance off number by number. Adding the numbers together first
    # would let a quiet one pay for a busy one, which Meta does not permit.
    allowance = settings["free_replies_per_number"]
    billable["service"] = sum(max(0, replies - allowance) for replies in settings["service"])

    costs = {kind: billable[kind] * (rates[kind] + markup[kind]) for kind in KINDS}
    before_tax = sum(costs.values())
    tax = before_tax * settings["tax_percent"] / 100
    return {"currency": settings["currency"], "billable": billable, "costs": costs,
            "before tax": before_tax, "tax": tax, "to pay": before_tax + tax}


def print_bill(bill: dict) -> None:
    print(f"{'Type':<16}{'Billable':>14}{'In ' + bill['currency']:>14}")
    for kind in KINDS:
        print(f"{kind:<16}{bill['billable'][kind]:>14,}{bill['costs'][kind]:>14,.2f}")
    for row in ("before tax", "tax", "to pay"):
        print(f"{row:<30}{bill[row]:>14,.2f}")


def self_test() -> None:
    pair = price_month({"service": [1500, 200], "tax_percent": 0})
    assert pair["billable"]["service"] == 500, "numbers must not share an allowance"
    assert round(pair["to pay"], 2) == 57.50
    assert price_month({})["to pay"] == 0
    try:
        price_month({"utilty": 5})
    except ValueError:
        return
    raise AssertionError("a misspelt key slipped through")


if __name__ == "__main__":
    self_test()
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as source:
            print_bill(price_month(json.load(source)))
    else:
        print("Example only: an imaginary furniture shop using two numbers.\n")
        print_bill(price_month({"marketing": 9000, "utility": 6000, "authentication": 500,
                                "service": [3200, 700]}))
