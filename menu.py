"""Menu class that holds all menu items and handles the csv file."""

import csv

from menu_item import MenuItem

FIELDS = ["item_id", "name", "category", "price"]


class Menu:
    """A collection of menu items stored by item id."""

    def __init__(self):
        """Create an empty menu."""
        self.items = {}

    def load_from_csv(self, path):
        """Load items from a csv file and return how many rows were skipped.

        Raises FileNotFoundError if the file does not exist. Rows with
        missing or invalid values are skipped instead of stopping the load.
        """
        self.items.clear()
        skipped = 0
        with open(path, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    item = MenuItem.from_row(row)
                except (ValueError, KeyError, AttributeError):
                    skipped += 1
                    continue
                self.items[item.item_id] = item
        return skipped

    def save_to_csv(self, path):
        """Write all menu items to a csv file."""
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for item in self.items.values():
                writer.writerow(item.to_row())

    def find_item(self, item_id):
        """Return the item with this id, or None if it does not exist."""
        return self.items.get(item_id)

    def add_item(self, name, category, price):
        """Add a new item with the next free id and return it."""
        if not name.strip() or not category.strip():
            raise ValueError("Name and category cannot be empty.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
        new_id = max(self.items, default=0) + 1
        item = MenuItem(new_id, name.strip(), category.strip(), price)
        self.items[new_id] = item
        return item

    def format_menu(self):
        """Return the whole menu as a text table."""
        if not self.items:
            return "The menu is empty."
        lines = [f"{'ID':<5}{'Name':<20}{'Category':<10}{'Price':>7}"]
        for item_id in sorted(self.items):
            lines.append(self.items[item_id].display_line())
        return "\n".join(lines)