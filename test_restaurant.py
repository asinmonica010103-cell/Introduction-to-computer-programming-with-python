"""Unit tests for the restaurant system."""

import tempfile
import unittest
from pathlib import Path

from bill import Bill
from menu import Menu
from menu_item import MenuItem
from order import Order


class TestMenuItem(unittest.TestCase):
    """Tests for the MenuItem class."""

    def test_from_row_converts_types(self):
        row = {"item_id": "3", "name": " Soup ", "category": "Starter",
               "price": "4.5"}
        item = MenuItem.from_row(row)
        self.assertEqual(item.item_id, 3)
        self.assertEqual(item.name, "Soup")
        self.assertEqual(item.price, 4.5)

    def test_update_price_rejects_zero(self):
        item = MenuItem(1, "Soup", "Starter", 4.5)
        with self.assertRaises(ValueError):
            item.update_price(0)


class TestMenu(unittest.TestCase):
    """Tests for the Menu class."""

    def test_load_skips_bad_rows(self):
        text = ("item_id,name,category,price\n"
                "1,Soup,Starter,4.50\n"
                "2,Cake,Dessert,abc\n")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "menu.csv"
            path.write_text(text, encoding="utf-8")
            menu = Menu()
            skipped = menu.load_from_csv(path)
        self.assertEqual(skipped, 1)
        self.assertEqual(len(menu.items), 1)

    def test_load_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            Menu().load_from_csv("no_such_file.csv")

    def test_add_item_gets_next_id(self):
        menu = Menu()
        menu.add_item("Soup", "Starter", 4.5)
        item = menu.add_item("Tea", "Drink", 2.0)
        self.assertEqual(item.item_id, 2)

    def test_add_item_rejects_bad_price(self):
        with self.assertRaises(ValueError):
            Menu().add_item("Soup", "Starter", -1)

    def test_save_and_reload(self):
        menu = Menu()
        menu.add_item("Soup", "Starter", 4.5)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "menu.csv"
            menu.save_to_csv(path)
            reloaded = Menu()
            reloaded.load_from_csv(path)
        self.assertEqual(reloaded.find_item(1).name, "Soup")


class TestOrder(unittest.TestCase):
    """Tests for the Order class."""

    def setUp(self):
        self.pizza = MenuItem(1, "Pizza", "Main", 10.0)
        self.order = Order(1, 4)

    def test_add_same_item_twice_merges_quantity(self):
        self.order.add_item(self.pizza, 1)
        self.order.add_item(self.pizza, 2)
        self.assertEqual(self.order.lines[1][1], 3)

    def test_add_invalid_quantity(self):
        with self.assertRaises(ValueError):
            self.order.add_item(self.pizza, 0)

    def test_remove_item_and_remove_line(self):
        self.order.add_item(self.pizza, 2)
        self.order.remove_item(1, 1)
        self.assertEqual(self.order.lines[1][1], 1)
        self.order.remove_item(1, 1)
        self.assertTrue(self.order.is_empty())

    def test_remove_missing_item(self):
        with self.assertRaises(ValueError):
            self.order.remove_item(99)

    def test_subtotal(self):
        self.order.add_item(self.pizza, 2)
        self.order.add_item(MenuItem(2, "Cola", "Drink", 2.5), 2)
        self.assertEqual(self.order.calculate_subtotal(), 25.0)


class TestBill(unittest.TestCase):
    """Tests for the Bill class."""

    def make_order(self, quantity):
        order = Order(1, 1)
        order.add_item(MenuItem(1, "Pizza", "Main", 10.0), quantity)
        return order

    def test_small_bill_has_no_discount(self):
        bill = Bill(self.make_order(2))
        self.assertEqual(bill.calculate_discount(), 0.0)
        self.assertEqual(bill.calculate_tax(), 2.0)
        self.assertEqual(bill.calculate_total(), 22.0)

    def test_large_bill_gets_discount(self):
        bill = Bill(self.make_order(6))
        self.assertEqual(bill.calculate_discount(), 3.0)
        self.assertEqual(bill.calculate_tax(), 5.7)
        self.assertEqual(bill.calculate_total(), 62.7)

    def test_save_to_file(self):
        bill = Bill(self.make_order(1))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bills.txt"
            bill.save_to_file(path)
            content = path.read_text(encoding="utf-8")
        self.assertIn("Total", content)
        self.assertIn("Pizza", content)


if __name__ == "__main__":
    unittest.main()