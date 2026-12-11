class Discount:
    # Base rule: no discount
    def apply(self, total):
        return total

class StudentDiscount(Discount):
    # Extends Discount: 10% off
    def apply(self, total):
        return total * 0.90

class PromoDiscount(Discount):
    # Extends Discount: 200 KES off
    def apply(self, total):
        return max(0, total - 200)

class Checkout:
    # Works with ANY discount rule without changing its code!
    def final_price(self, total, discount_rule):
        return discount_rule.apply(total)

# --- Test Your Open/Closed Design ---
checkout = Checkout()
bill = 1000

print("Regular:", checkout.final_price(bill, Discount()))
print("Student (10% off):", checkout.final_price(bill, StudentDiscount()))
print("Promo (200 off):", checkout.final_price(bill, PromoDiscount()))
