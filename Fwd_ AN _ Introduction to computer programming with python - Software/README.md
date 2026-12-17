# Restaurant System

A small menu-driven Python program that manages a restaurant menu,
customer orders and bills. Menu data is stored in a csv file and bills
are saved to a text file.

## Installation and execution

1. Install Python 3.8 or newer.
2. Clone this repository and open the project folder.
3. Run the program with `python main.py`.
4. Run the tests with `python -m unittest -v`.

No external libraries are needed.

## Example usage

```
Choose an option: 2
Table number: 4
Started order 1 for table 4.
Choose an option: 3
Item id: 3
Quantity: 2
Added Margherita Pizza.
Choose an option: 6
```

## Key features

- View the menu loaded from a csv file
- Start orders for a table, add and remove items
- Bill with 10% tax and a 5% discount for subtotals of 50 or more
- Bills saved to `data/bills.txt`
- Add new menu items, saved back to `data/menu.csv`
- Input validation and error handling

## Files

- `main.py`: interactive menu and program flow
- `menu_item.py`: MenuItem class
- `menu.py`: Menu class and csv handling
- `order.py`: Order class
- `bill.py`: Bill class
- `test_restaurant.py`: unit tests
- `data/menu.csv`: sample menu data