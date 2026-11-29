"""Cart arithmetic for the demo shop."""
from .rates import tax_rate

DISCOUNTS = {"SAVE10": 10, "VIP20": 20, "NONE": 0}


def line_total(price, qty):
    return round(price * qty, 2)


def subtotal(items):
    return round(sum(line_total(p, q) for p, q in items), 2)


def discount_pct(code):
    return DISCOUNTS.get(code, 0)


def apply_discount(amount, code):
    return round(amount * (100 - discount_pct(code)) / 100, 2)


def total(items, code=None, region="TW"):
    amount = subtotal(items)
    if code:
        amount = apply_discount(amount, code)
    return round(amount * (1 + tax_rate(region)), 2)


def rank_items(items):
    """Most expensive line first; ties keep insertion order."""
    return sorted(items, key=lambda it: -line_total(*it), reverse=True)
