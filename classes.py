"""Classes for the restaurant ordering system"""
import time
import csv
from datetime import datetime


class Restaurant:
    """Hold the info of tables and payments"""

    def __init__(self, name):
        self.name = name
        self.tables = []
        self.payments = []

    def add_table(self, table):
        """Add a table, or raise ValueError if its number is already open."""
        if self.find_table(table.table_number) is not None:
            raise ValueError(f'Table {table.table_number} is already open.')
        self.tables.append(table)

    def add_payment(self, payment):
        """Store list of payments"""
        self.payments.append(payment)

    def save_payment(self, payment):
        """Append each payment with date and time to payment file"""
        now = datetime.now().strftime('%d-%m-%Y %H:%M')
        with open('payment.csv', 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([now, payment.table_number,
                             payment.amount, payment.method])

    def close_table(self, table):
        """Remove paid table from open tables"""
        self.tables.remove(table)

    def total_sales(self):
        """Return the sum of payments"""
        total_sales = 0
        for payment in self.payments:
            total_sales += payment.amount
        return total_sales

    def show_payments(self):
        """Print all the payment and total sale,
            and messege if there is not any"""

        if self.payments:
            print("--- Today's payments ---")
            for payment in self.payments:
                print(payment)
            print('='*28)
            print(f'Total sales: {self.total_sales():.2f} €')
        else:
            print('NO payment yet!')

    def find_table(self, number):
        """Return the open table with this number, or None if not found."""
        for table in self.tables:
            if table.table_number == number:
                return table
        return None


class Table:
    """One restaurant table with its number, guests and orders"""

    def __init__(self, table_number, guests):
        self.table_number = table_number
        self.guests = guests
        self.orders = []

    def add_order(self, item):
        """Add orders(FOOD OR DRINK) to existing table"""

        self.orders.append(item)

    def show_orders(self):
        """Print all items ordered at this table, or a message if none"""
        if self.orders:  # does table has any order
            for item in self.orders:
                print(f'   -{item}')
        else:
            print('No orders yet!')

    def total(self):
        """Return the total price of all items in this table"""
        total_price = 0
        for item in self.orders:
            total_price += item.price
        return total_price

    def show_bill(self):
        """Print this table's bill, all ordered items and the total"""
        print(f'---Bill for Table {self.table_number}---')
        counts = {}
        prices = {}
        for item in self.orders:
            # Here we count how many times each item was orderd
            counts[item.name] = counts.get(item.name, 0) + 1
            prices[item.name] = item.price
        for name, quantity in counts.items():
            # total price of repeated item
            line_total = quantity * prices[name]
            print(f'{quantity} x {name:.<14}{line_total:>7.2f} €')
        print('='*28)
        print(f'Total amount to pay: {self.total():.2f} €')

    def __str__(self):
        return f'Table {self.table_number} with {self.guests} guests'


class Menu:
    """Two menus, one for Food and one for Drinks possible to show
    and add items"""

    def __init__(self):
        self.food = []
        self.drink = []

    def add_food(self, item):
        """Add a food to the food menu"""
        self.food.append(item)

    def add_drink(self, item):
        """Add a drink to drink menu"""
        self.drink.append(item)

    def show_food(self):
        """Print all food items, or a message if there are none"""
        if self.food:
            print('--- Food Menu ---')
            counter = 1
            for item in self.food:
                print(f'{counter}. {item}')
                counter += 1
        else:
            print('The food menu is empty.')

    def show_drink(self):
        """Print all drinks items, or a message if there are none"""

        if self.drink:
            print('--- Drink Menu ---')
            counter = 1
            for item in self.drink:
                print(f'{counter}. {item}')
                counter += 1
        else:
            print('The drink menu is empty.')

    def get_food(self, number):
        """Return the Food item by number index, and None if invalid"""

        if 1 <= number <= len(self.food):
            return self.food[number - 1]
        return None

    def get_drink(self, number):
        """Return the Drink item by number index and None if invalid"""
        if 1 <= number <= len(self.drink):
            return self.drink[number - 1]
        return None


class Payment:
    """Payment of a table with amount and method"""

    def __init__(self, table_number, amount, method):
        self.table_number = table_number
        self.amount = amount
        self.method = method

    def __str__(self):
        return (f'Table {self.table_number}, paid {self.amount:.2f} € '
                f'by {self.method}')


class MenuItem:
    """Item on the menu with name, price, and vegetarian flag"""

    def __init__(self, name, price, vegetarian=False):
        self.name = name
        self.price = price
        self.vegetarian = vegetarian

    def __str__(self):
        label = ' (vegetarian)' if self.vegetarian else ''
        return f'{self.name:.<18}{self.price:>6.2f} €{label}'


class Display:
    """Everything the user sees and types: menus and input"""

    @staticmethod
    def display_menu():
        """Display main menu"""
        time.sleep(2)
        print("\n*** My Place  ***")
        print("1. Open a table")
        print("2. Show open tables")
        print("3. Show Food menu")
        print("4. Show Drink menu")
        print("5. Take an order")
        print("6. Show today's sales")
        print("7. Exit")

    @staticmethod
    def display_table_menu():
        """options for the selected table"""
        print('1. Add food')
        print('2. Add drink')
        print('3. Show the bill')
        print('4. Back to main menu')

    @staticmethod
    def display_pay_menu():
        """payment options"""
        print('1. Pay by cash')
        print('2. Pay by card')
        print('3. Back')

    @staticmethod
    def get_user_choice():
        """Ask the user for a main-menu to choose one option"""
        choice = input("Please choose 1 - 7\n")
        return choice

    @staticmethod
    def get_number(prompt):
        """Ask until the user enters a whole number, then return it"""
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print('Please enter a number.')
