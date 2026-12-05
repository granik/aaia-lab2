"""Pricing calculation. Support has reported incorrect customer totals."""
from decimal import Decimal, ROUND_HALF_UP
from .validation import validate_order


def quote(lines, discount=Decimal("0")):
    validate_order(lines, discount)
    cents = Decimal("0.01")
    subtotal = sum(
        (line["unit_price"] * line["quantity"]).quantize(cents, rounding=ROUND_HALF_UP)
        for line in lines
    )
    discount_amount = (subtotal * discount).quantize(cents, rounding=ROUND_HALF_UP)
    discounted_goods = subtotal - discount_amount
    shipping = Decimal("0") if discounted_goods >= Decimal("100.00") else Decimal("5.00")
    total = discounted_goods + shipping
    return {"subtotal": subtotal, "shipping": shipping, "total": total}
