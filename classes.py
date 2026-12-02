import time
import csv
from datetime import datetime


class Restaurant:
    """Hold the info of tables"""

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
        self.payments.append(payment)

    def save_payment(self, payment):
        now = datetime.now().strftime('%d-%m-%Y %H:%M')
        with open('payment.csv', 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([now, payment.table_number, payment.amount, payment.method])

    def close_table(self, table):
        self.tables.remove(table)

    def total_sales(self):
        """Return the sum of all bills has paid"""
        total_sales = 0
        for payment in self.payments:
            total_sales += payment.amount
        return total_sales
    
    def show_payments(self):
        """Print all the payment and total sale, and messege if there is not any"""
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
        if self.orders:                 # does table has any order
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
        print(f'---Bill for table {self.table_number}---')
        counts = {}  # Use dictionaries
        prices = {}
        for item in self.orders:
            counts[item.name] = counts.get(item.name, 0) + 1    # Here we count how many times an item repeated
            prices[item.name] = item.price
        for name, quantity in counts.items():
            line_total = quantity * prices[name]   # Calculate the total price of repeated item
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
        self.food.append(item)

    def add_drink(self, item):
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
        """""Print all drinks items, or a message if there are none"""

        if self.drink:
            print('--- Drink Menu ---')
            counter = 1
            for item in self.drink:
                print(f'{counter}. {item}')
                counter += 1
        else:
            print('The drink menu is empty.')

    def get_food(self, number):
        """Return the Food item by number index"""

        if 1 <= number <= len(self.food):
            return self.food[number - 1]
        return None

    def get_drink(self, number):
        """Return the Drink item by number index"""
        if 1 <= number <= len(self.drink):
            return self.drink[number - 1]
        return None

class Payment:
    """Payment methodes"""

    def __init__(self, table_number, amount, method):
        self.table_number = table_number
        self.amount = amount
        self.method = method

    def __str__(self):
        return f'Table {self.table_number}, paid {self.amount:.2f} by {self.method}'

class MenuItem:
    """Menu Items"""

    def __init__(self, name, price, vegetarian=False):
        self.name = name
        self.price = price
        self.vegetarian = vegetarian

    def __str__(self):
        label = ' (vegetarian)' if self.vegetarian else ''
        return f'{self.name:.<18}{self.price:>6.2f} €{label}'


class Display:
    """All function regarding to display text for user"""

    @staticmethod
    def display_menu():
        time.sleep(2)
        print("\n*** My Place  ***")
        print("1. Open a table")
        print("2. Show open tables")
        print("3. Show Food menu")
        print("4. Show Drink menu")
        print("5. Take an order")
        print("6. Show today's sales")
        print("7. Exit")

    def get_user_choice():
        choice = input("Please choose 1 - 6\n")
        return choice
    
    def get_number(prompt):
        """Ask until the user enters a whole number, then return it"""
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print('Please enter a number.')


if __name__ == '__main__':
    menu = Menu()
    Restaurant('My Place')
    r = Restaurant('My Place')
    r.save_payment(Payment(2, 21.50, 'cash'))
    r.save_payment(Payment(5, 34.00, 'card'))