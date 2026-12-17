"""Bill class that turns an order into a final bill."""

from datetime import datetime

TAX_RATE = 0.10
DISCOUNT_RATE = 0.05
DISCOUNT_THRESHOLD = 50.0


class Bill:
    """A bill for one order, with tax and an optional discount."""

    def __init__(self, order):
        """Create a bill for an order and record the time."""
        self.order = order
        self.created_at = datetime.now()

    def calculate_discount(self):
        """Return a 5 percent discount if the subtotal is 50 or more."""
        subtotal = self.order.calculate_subtotal()
        if subtotal >= DISCOUNT_THRESHOLD:
            return round(subtotal * DISCOUNT_RATE, 2)
        return 0.0

    def calculate_tax(self):
        """Return the tax charged on the subtotal after the discount."""
        taxable = self.order.calculate_subtotal() - self.calculate_discount()
        return round(taxable * TAX_RATE, 2)

    def calculate_total(self):
        """Return the final amount the customer has to pay."""
        subtotal = self.order.calculate_subtotal()
        total = subtotal - self.calculate_discount() + self.calculate_tax()
        return round(total, 2)

    def format_bill(self):
        """Return the full bill as text."""
        time_text = self.created_at.strftime("%Y-%m-%d %H:%M")
        lines = [
            "Python Bistro",
            time_text,
            "-" * 32,
            self.order.format_order(),
            "-" * 32,
            f"{'Subtotal':<22}{self.order.calculate_subtotal():>10.2f}",
            f"{'Discount':<22}{-self.calculate_discount():>10.2f}",
            f"{'Tax (10%)':<22}{self.calculate_tax():>10.2f}",
            f"{'Total':<22}{self.calculate_total():>10.2f}",
        ]
        return "\n".join(lines)

    def save_to_file(self, path):
        """Append the bill to a text file. Raises OSError on failure."""
        with open(path, "a", encoding="utf-8") as file:
            file.write(self.format_bill() + "\n\n")