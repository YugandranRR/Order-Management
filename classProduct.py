class Product:

    def __init__(self, pid, name, price, stock):
        self.pid = pid
        self.name = name
        self.price = price
        self.stock = stock


class Cart:

    def __init__(self):
        self.items = []

    def add_product(self, product, qty):

        if qty > product.stock:
            print("Not enough stock")
            return

        self.items.append([product, qty])
        print("Added to cart")

    def view_cart(self):

        total = 0

        print("\nCart Details")

        for product, qty in self.items:

            subtotal = product.price * qty

            print(
                product.name,
                "Qty:", qty,
                "Price:", product.price,
                "Subtotal:", subtotal
            )

            total += subtotal

        print("Total Amount =", total)

    def checkout(self):

        if len(self.items) == 0:
            print("Cart is Empty")
            return

        total = 0

        for product, qty in self.items:

            product.stock -= qty
            total += product.price * qty

        print("Order Placed Successfully")
        print("Total Amount =", total)

        self.items.clear()


p1 = Product(1, "Laptop", 50000, 5)
p2 = Product(2, "Mouse", 1000, 10)

cart = Cart()

while True:

    print("""
1. View Products
2. Add To Cart
3. View Cart
4. Checkout
5. Exit
""")

    choice = int(input("Enter Choice: "))

    if choice == 1:

        print("\nAvailable Products")

        print(p1.pid, p1.name, p1.price, "Stock:", p1.stock)
        print(p2.pid, p2.name, p2.price, "Stock:", p2.stock)

    elif choice == 2:

        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter Quantity: "))

        if pid == 1:
            cart.add_product(p1, qty)

        elif pid == 2:
            cart.add_product(p2, qty)

    elif choice == 3:

        cart.view_cart()

    elif choice == 4:

        cart.checkout()

    elif choice == 5:

        break