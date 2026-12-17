"""Order class that stores the items a table has ordered."""


class Order:
    """An order for one table, made of menu items and quantities."""

    def __init__(self, order_id, table_number):
        """Create an empty order for a table."""
        self.order_id = order_id
        self.table_number = table_number
        # Maps item id to a list of [menu item, quantity]
        self.lines = {}

    def add_item(self, item, quantity=1):
        """Add a quantity of a menu item. Raises ValueError if invalid."""
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1.")
        if item.item_id in self.lines:
            self.lines[item.item_id][1] += quantity
        else:
            self.lines[item.item_id] = [item, quantity]

    def remove_item(self, item_id, quantity=1):
        """Remove a quantity of an item. Raises ValueError if invalid."""
        if item_id not in self.lines:
            raise ValueError("That item is not in the order.")
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1.")
        self.lines[item_id][1] -= quantity
        # Remove the whole line once nothing is left
        if self.lines[item_id][1] <= 0:
            del self.lines[item_id]

    def calculate_subtotal(self):
        """Return the total price of all items before tax and discount."""
        total = 0.0
        for item, quantity in self.lines.values():
            total += item.price * quantity
        return round(total, 2)

    def is_empty(self):
        """Return True if the order has no items."""
        return len(self.lines) == 0

    def format_order(self):
        """Return the order as text, one line per item."""
        lines = [f"Order {self.order_id} (Table {self.table_number})"]
        if self.is_empty():
            lines.append("No items yet.")
        for item, quantity in self.lines.values():
            line_total = item.price * quantity
            lines.append(f"{quantity} x {item.name:<20}{line_total:>8.2f}")
        return "\n".join(lines)