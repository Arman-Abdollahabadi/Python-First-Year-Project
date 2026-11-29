"""Restaurant ordering system"""

import classes


def main():
    """Restaurant ordering system: main menu"""

    restaurant = classes.Restaurant('My Place')
    menu = create_menu()
    play = True
    while play:
        classes.Display.display_menu()
        choice = classes.Display.get_user_choice()
        if choice == '1':
            number_table = int(input('Add table number: '))
            guests_number = int(input('How many guests: '))
            new_table = classes.Table(number_table, guests_number)
            restaurant.add_table(new_table)
            print(f'{new_table} opened')
        elif choice == '2':
            if len(restaurant.tables) != 0:
                print('Open tables:')
                for table in restaurant.tables:
                    print(f'{table}')
            else:
                print('No open table')
        elif choice == '3':
             menu.show_food()
        elif choice == '4':
            menu.show_drink()
        elif choice == '5':
            print('Exit, have a nice shift')
            play = False
        else:
            print('invalid option ! try again')

def create_menu():
    """Resturant Menu with all food and drinks items"""
    menu = classes.Menu()
    menu.add_food(classes.MenuItem('Pizza', 9.50))
    menu.add_food(classes.MenuItem('Dönner', 8.00))
    menu.add_food(classes.MenuItem('Pasta', 8.50))
    menu.add_food(classes.MenuItem('lettuce salad', 6.00, vegetarian=True))
    menu.add_food(classes.MenuItem('French fries', 4.50, vegetarian=True))
    menu.add_drink(classes.MenuItem('Cola', 2.50))
    menu.add_drink(classes.MenuItem('Beer', 4.50))
    menu.add_drink(classes.MenuItem('Mojito', 6.50))
    menu.add_drink(classes.MenuItem('Sparkling Water', 4.50))
    menu.add_drink(classes.MenuItem('Still Water', 4.50))
    return menu


if __name__ == "__main__":
    main()
