class ShoppingCart:
    # S: Only manages adding and holding items
    def __init__(self):
        self.items = []

    def add_item(self, name, price, qty):
        self.items.append({"name": name, "price": price, "qty": qty})

class BillCalculator:
    # S: Only handles math and totals
    def get_total(self, cart):
        total = 0
        for item in cart.items:
            total += item["price"] * item["qty"]
        return total

class ReceiptSaver:
    # S: Only saves the receipt to a file
    def save(self, cart, total):
        with open("receipt.txt", "a") as file:
            file.write("--- NEW ORDER ---\n")
            for item in cart.items:
                file.write(f"{item['name']} x{item['qty']}\n")
            file.write(f"Total: {total} KES\n\n")

# --- Running the App ---
menu = {"pizza": 800, "chapo": 30, "beans": 100, "shawarma": 350}
cart = ShoppingCart()

print("Menu:", menu)

while True:
    choice = input("Order item (or 'done'): ").strip().lower()
    if choice == "done":
        break
    if choice in menu:
        try:
            qty = int(input("Quantity: "))
            cart.add_item(choice, menu[choice], qty)
            print("Added!")
        except ValueError:
            print("Enter a valid number.")
    else:
        print("Not on menu.")

calculator = BillCalculator()
total = calculator.get_total(cart)

saver = ReceiptSaver()
saver.save(cart, total)

print("Final Total:", total, "KES (Saved to receipt.txt)")

