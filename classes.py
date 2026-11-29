import time


class Restaurant:
    """Hold the info of tables"""

    def __init__(self, name):
        self.name = name
        self.tables = []

    def add_table(self, table):
        self.tables.append(table)


class Table:
    """One restaurant table with its number, guests and orders"""

    def __init__(self, table_number, guests):
        self.table_number = table_number
        self.guests = guests
        self.orders = []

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
        if self.food:                      # does the list have items?
            print('--- Food menu ---')     # header, once
            for item in self.food:         # one item per round
                print(item)                # print that item
        else:
            print('The food menu is empty.')

    def show_drink(self):
        """""Print all drinks items, or a message if there are none"""
        if self.drink:
            print('--- Drink menu ---')
            for item in self.drink:
                print(item)
        else:
            print('The Drink menu is empty.')


class MenuItem:
    """Menu Items"""

    def __init__(self, name, price, vegetarian=False):
        self.name = name
        self.price = price
        self.vegetarian = vegetarian

    def __str__(self):
        label = ' (vegetarian)' if self.vegetarian else ''
        return f'{self.name} - {self.price:.2f}€  {label}'


class Display:
    """All function regarding to display text for user"""

    @staticmethod
    def display_menu():
        time.sleep(1)
        print("\n*** My Place  ***")
        print("1. Open a table")
        print("2. Show open tables")
        print("3. Exit")

    def get_user_choice():
        choice = input("Please choose 1, 2 or 3\n")
        return choice


if __name__ == '__main__':
    menu = Menu()
    menu.add_food(MenuItem('Pizza', 9.50))
    menu.add_food(MenuItem('Lettuce Salad', 4.00, True))
    menu.add_drink(MenuItem('Cola', 2.50))
    menu.show_food()
    menu.show_drink()
