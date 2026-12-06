# checkout.py
# Updated 2023: refactored by Bob, now uses the new tax table
# TODO: fix later

TAX_RATE = 0.15  # tax


def cart_subtotal(items):
    # Step 1: create a variable to hold the total
    total = 0
    # Step 2: loop through each item
    for item in items:
        # Step 3: add price times quantity to the total
        total += item["price_cents"] * item["quantity"]
    # Step 4: return the total
    return total


def checkout_total(items):
    # get the subtotal
    subtotal = cart_subtotal(items)
    # old way, keep just in case
    # tax = subtotal * 0.14
    # calculate the tax
    tax = round(subtotal * TAX_RATE)
    # return subtotal plus tax
    return subtotal + tax
