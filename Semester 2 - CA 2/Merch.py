def calculate_discount(order_value):

    if isinstance(order_value, bool):
        return None

    if not isinstance(order_value, (int, float)):
        return None

    if order_value < 0 or order_value > 10000:
        return None

    if order_value < 50:
        discount = 0
    elif order_value < 100:
        discount = 0.05
    elif order_value < 200:
        discount = 0.10
    else:
        discount = 0.15

    final_price = order_value * (1 - discount)

    return round(final_price, 2)
