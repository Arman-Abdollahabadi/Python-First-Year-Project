# My Place: Restaurant Ordering System

A console application for restaurant staff to manage a shift: open tables,
take food and drink orders, print grouped bills, take cash or card payments,
and keep track of the day's sales. Every payment is saved to a CSV file.

This project was built for the B100 Programming module at Gisma University
of Applied Sciences.

## Features

- Open tables with a table number and number of guests (duplicate table
  numbers are rejected)
- Show all open tables together with their current orders
- Separate food and drink menus, with vegetarian dishes marked
- Take orders for a table by choosing items by number
- Pay by cash or card; the table is closed after a successful payment
- Show today's payments and total sales
- Each payment is appended to `payment.csv` with date and time

## Library

- only the standard library (`csv`, `datetime`, `time`)

## How to run

```bash
git clone https://github.com/Arman-Abdollahabadi/Python-First-Year-Project.git
cd Python-First-Year-Project
python main.py
```

## How to use

1. Choose **1. Open a table**, then enter the table number and the number
   of guests.
2. Choose **5. Take an order** and enter the table number. In the table menu:
   - **Add food** / **Add drink**: the menu is shown with numbers; type the
     number of the item to add it to the table
   - **Show the bill**: shows the grouped bill and the payment options
     (cash, card or back)
   - **Back to main menu**
3. After paying, the table is closed and the payment is saved.
4. Choose **6. Show today's sales** to see all payments and the total.
5. Choose **7. Exit** to end the program.

Options 3 and 4 show the food and drink menus without ordering.

## Project structure

| File | Contents |
|---|---|
| `main.py` | The main menu loop, the table sub-menu, and the starting menu (`create_menu`) |
| `classes.py` | All classes of the program|

| Class | Responsibility |
|---|---|
| `Restaurant` | Holds the open tables and payments; opens, finds and closes tables; saves payments and calculates total sales |
| `Table` | One table with its number, guests and orders; shows its orders and its grouped bill, and calculates its total |
| `Menu` | The food and drink lists; shows them with numbers and returns an item by its number |
| `MenuItem` | One menu item with a name, price and vegetarian flag |
| `Payment` | One payment with the table number, amount and method |
| `Display` | Everything the user sees and types: menus, choices and number input |


## Data storage

Each successful payment is appended as one line to `payment.csv` in the
project folder. The file is created automatically on the first payment.
Each line contains:

```
date and time,table number,amount,method
06-12-2026 15:40,2,21.5,Card
```

`payment.csv` is listed in `.gitignore`, so test data is not uploaded to GitHub.

## Error handling

| Situation | What happens |
|---|---|
| Letters instead of a number like `abc` | `ValueError` is caught; the program asks again |
| Opening a table number that is already open | `Restaurant.add_table` raises `ValueError`; a message is shown and the table is not added |
| Ordering for a table that is not open | A message is shown; back to the main menu |
| An item number that is not on the menu | A message is shown; nothing is added |
| `payment.csv` is locked, e.g. open in Excel | `PermissionError` is caught; the payment is **not** recorded and the table stays open, so it can be paid again after closing the file |

## Limitations and future work

- Open tables and their orders are kept in memory only; if the program
  closes, they are lost. Only payments are saved to a file.
- Orders cannot be changed after they are taken: items cannot be removed,
  and an order cannot be moved to another table.
- The program runs in the terminal; a graphical user interface (GUI)
  would be more user-friendly.

## Author

Arman Abdollahabadi, BSc Data Science, AI and Digital Business,
Gisma University of Applied Sciences