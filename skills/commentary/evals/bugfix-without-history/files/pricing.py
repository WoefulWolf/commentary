def apply_discount(price_cents: int, percent: float) -> int:
    """Return the price after a percentage discount, in cents."""
    return int(price_cents * (1 - percent / 100))


def order_total(lines: list[tuple[int, int, float]]) -> int:
    """Sum (unit_price_cents, quantity, discount_percent) order lines, in cents."""
    return sum(apply_discount(price, percent) * quantity for price, quantity, percent in lines)
