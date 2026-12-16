class Donation:
    def __init__(self, donor, item, quantity, price):
        self.donor = donor
        self.item = item
        self.quantity = quantity
        self.price = price

    def total(self):
        return self.quantity * self.price

    def can_donate(self):
        if self.quantity > 10:
            return False
        return True

    def __str__(self):
        return f"{self.donor} donated {self.quantity} {self.item}"

    def to_dict(self):
        return {
            "donor": self.donor,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price
        }


donations = [
    Donation("Z", "Pancit Canton", 5, 25),
    Donation("O", "San Marino Tuna", 4, 45),
    Donation("E", "Water", 3, 20)
]

for d in donations:
    print(f"{d.donor} gave {d.quantity} {d.item}, total is {d.total()}")
    print(d.to_dict())
    print(d)


valid = Donation("Jepoy", "Rice", 5, 55)
invalid = Donation("Charlim", "Rice", 15, 55)

print("Valid case:", valid.can_donate())
print("Invalid case:", invalid.can_donate())