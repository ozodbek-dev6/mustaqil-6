def show_discount(distance: float) -> float:
    if distance > 10:
        return 0.1
    else:
        return 0.0


def calculate_fare(distance: float, transport_type: str) -> float:
    if transport_type == "bus":
        price = 0.5 * distance

    elif transport_type == "taxi":
        price = 1.0 + 0.2 * distance

    elif transport_type == "metro":
        price = 1.0

    discount = show_discount(distance)

    total = price * (1 - discount)

    return round(total, 2)


print(show_discount(5))
print(show_discount(12))

print(calculate_fare(5, "bus"))
print(calculate_fare(12, "taxi"))
print(calculate_fare(15, "metro"))