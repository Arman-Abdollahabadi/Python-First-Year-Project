import time


class Restaurant:
    """Hold the info of tables"""

    def __init__(self, name):
        self.name = name
        self.tables = []

    def add_table(self, table):
        self.tables.append(table)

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
        time.sleep(5)
        print("\n*** My Place  ***")
        print("1. Open a table")
        print("2. Show open tables")
        print("3. Show Food menu")
        print("4. Show Drink menu")
        print("5. Take an order")
        print("6. Exit")

    def get_user_choice():
        choice = input("Please choose 1 - 6\n")
        return choice


if __name__ == '__main__':
    menu = Menu()
    Restaurant('My Place')
    menu.add_drink(MenuItem('Cola', 2.50))
    print(menu.get_drink(1))    # Cola...
    print(menu.get_drink(2))    # None (only 1 drink)