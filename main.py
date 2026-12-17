"""Menu-driven restaurant system. Run this file to start the program."""

from pathlib import Path

from bill import Bill
from menu import Menu
from order import Order

DATA_DIR = Path(__file__).parent / "data"
MENU_FILE = DATA_DIR / "menu.csv"
BILLS_FILE = DATA_DIR / "bills.txt"


def print_options():
    """Print the main menu options."""
    print("\nRestaurant System")
    print("1. View menu")
    print("2. Start a new order")
    print("3. Add item to order")
    print("4. Remove item from order")
    print("5. View current order")
    print("6. Print and save bill")
    print("7. Add a new menu item")
    print("0. Exit")


def read_int(prompt):
    """Keep asking until the user types a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def add_to_order(menu, order):
    """Ask for an item id and quantity and add it to the order."""
    print(menu.format_menu())
    item = menu.find_item(read_int("Item id: "))
    if item is None:
        print("There is no item with that id.")
        return
    try:
        order.add_item(item, read_int("Quantity: "))
        print(f"Added {item.name}.")
    except ValueError as error:
        print(error)


def remove_from_order(order):
    """Ask for an item id and quantity and remove it from the order."""
    print(order.format_order())
    item_id = read_int("Item id to remove: ")
    quantity = read_int("Quantity to remove: ")
    try:
        order.remove_item(item_id, quantity)
        print("Order updated.")
    except ValueError as error:
        print(error)


def checkout(order):
    """Print and save the bill. Return None when the order is closed."""
    if order.is_empty():
        print("The order is empty, add some items first.")
        return order
    bill = Bill(order)
    print("\n" + bill.format_bill())
    try:
        bill.save_to_file(BILLS_FILE)
        print("\nBill saved to file.")
    except OSError:
        print("\nCould not save the bill to file.")
    return None


def add_menu_item(menu):
    """Ask for details of a new item, add it and save the menu."""
    name = input("Item name: ")
    category = input("Category: ")
    try:
        price = float(input("Price: "))
        item = menu.add_item(name, category, price)
        menu.save_to_csv(MENU_FILE)
        print(f"Added {item.name} with id {item.item_id}.")
    except ValueError as error:
        print(f"Invalid input: {error}")
    except OSError:
        print("The item was added but the menu file could not be saved.")


def main():
    """Load the menu and run the main loop until the user exits."""
    menu = Menu()
    try:
        skipped = menu.load_from_csv(MENU_FILE)
        if skipped:
            print(f"Warning: {skipped} invalid menu rows were skipped.")
    except FileNotFoundError:
        print("Menu file not found, starting with an empty menu.")

    order = None
    next_order_id = 1

    while True:
        print_options()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye.")
            break
        elif choice == "1":
            print(menu.format_menu())
        elif choice == "2":
            table = read_int("Table number: ")
            order = Order(next_order_id, table)
            next_order_id += 1
            print(f"Started order {order.order_id} for table {table}.")
        elif choice == "7":
            add_menu_item(menu)
        elif choice in ("3", "4", "5", "6") and order is None:
            print("Start a new order first (option 2).")
        elif choice == "3":
            add_to_order(menu, order)
        elif choice == "4":
            remove_from_order(order)
        elif choice == "5":
            print(order.format_order())
        elif choice == "6":
            order = checkout(order)
        else:
            print("Invalid option, please try again.")


if __name__ == "__main__":
    main()