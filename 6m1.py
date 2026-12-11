def add_to_cart(cart, product, price, quantity):
    if product in cart:
        cart[product]["qty"] += quantity
    else:
        cart[product] = {"price": price, "qty": quantity}


def remove_from_cart(cart, product):
    if product in cart:
        del cart[product]
        return True
    return False


def total_price(cart):
    total = 0.0

    for product in cart:
        total += cart[product]["price"] * cart[product]["qty"]

    return total


cart = {}

product = input("Mahsulot nomi: ")
price = float(input("Narxi: "))
quantity = int(input("Soni: "))

add_to_cart(cart, product, price, quantity)

print("Umumiy narx:", total_price(cart))

product = input("O'chiriladigan mahsulot: ")

print(remove_from_cart(cart, product))

print("Yakuniy narx:", total_price(cart))