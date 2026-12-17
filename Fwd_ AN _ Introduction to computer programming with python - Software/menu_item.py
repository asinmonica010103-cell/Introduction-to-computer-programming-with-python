"""MenuItem class for the restaurant system."""


class MenuItem:
    """A single dish or drink on the menu."""

    def __init__(self, item_id, name, category, price):
        """Create a menu item with an id, name, category and price."""
        self.item_id = item_id
        self.name = name
        self.category = category
        self.price = price

    @classmethod
    def from_row(cls, row):
        """Build a MenuItem from a csv row given as a dictionary."""
        return cls(
            int(row["item_id"]),
            row["name"].strip(),
            row["category"].strip(),
            float(row["price"]),
        )

    def to_row(self):
        """Return the item as a dictionary ready to be written to csv."""
        return {
            "item_id": self.item_id,
            "name": self.name,
            "category": self.category,
            "price": f"{self.price:.2f}",
        }

    def update_price(self, new_price):
        """Change the price. Raises ValueError if it is not positive."""
        if new_price <= 0:
            raise ValueError("Price must be greater than zero.")
        self.price = new_price

    def display_line(self):
        """Return one formatted line for showing the item in a table."""
        return (f"{self.item_id:<5}{self.name:<20}"
                f"{self.category:<10}{self.price:>7.2f}")