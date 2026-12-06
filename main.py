"""Restaurant ordering system: main menu and user interaction."""
import time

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
            number_table = classes.Display.get_number('Number of table: ')
            guests_number = classes.Display.get_number('How many guests: ')
            new_table = classes.Table(number_table, guests_number)
            try:
                restaurant.add_table(new_table)
            except ValueError as error:
                print(error)
            else:
                print(f'{new_table} opened')
        elif choice == '2':
            if len(restaurant.tables) != 0:
                print('Open tables:')
                for table in restaurant.tables:
                    print(f'{table}')
                    table.show_orders()
            else:
                print('No open table')
        elif choice == '3':
            menu.show_food()
        elif choice == '4':
            menu.show_drink()
        elif choice == '5':
            number = classes.Display.get_number('Table number: ')
            table = restaurant.find_table(number)
            if table is None:
                print(f'Table {number} is not open')
            else:
                print(f'Taking order for {table}')
                while True:
                    classes.Display.display_table_menu()
                    sub_choice = input('Choose 1-4:\n')

                    if sub_choice == '1':
                        menu.show_food()
                        number = classes.Display.get_number('Item number: ')
                        food_item = menu.get_food(number)
                        if food_item is None:
                            print('Invalid option, Try again!')
                        else:
                            table.add_order(food_item)
                            print(f'Added {food_item.name} to {table}')
                    elif sub_choice == '2':
                        menu.show_drink()
                        number = classes.Display.get_number('Item number: ')
                        drink_item = menu.get_drink(number)
                        if drink_item is None:
                            print('Invalid option, Try again!')
                        else:
                            table.add_order(drink_item)
                            print(f'Added {drink_item.name} to {table}')
                    elif sub_choice == '3':
                        table.show_bill()
                        classes.Display.display_pay_menu()
                        payment = input('Choose 1-3:\n')
                        if payment == '1':
                            method = 'Cash'
                            cash_payment = classes.Payment(
                                table.table_number, table.total(), method)
                            try:
                                restaurant.save_payment(cash_payment)
                            except PermissionError:
                                print('can not save to payment.csv. '
                                      'Close the Excel file and try again.')
                                break
                            else:
                                restaurant.add_payment(cash_payment)
                                restaurant.close_table(table)
                                print(f'{cash_payment}. TABLE CLOSED')
                                time.sleep(2)
                                break
                        elif payment == '2':
                            method = 'Card'
                            card_payment = classes.Payment(
                                table.table_number, table.total(), method)
                            try:
                                restaurant.save_payment(card_payment)
                            except PermissionError:
                                print('can not save to payment.csv. '
                                      'Close the Excel file and try again.')
                                break
                            else:
                                restaurant.add_payment(card_payment)
                                restaurant.close_table(table)
                                print(f'{card_payment}. TABLE CLOSED')
                                time.sleep(2)
                                break
                        elif payment == '3':
                            pass
                        else:
                            print('invalid option ! try again')

                    elif sub_choice == '4':
                        break
                    else:
                        print('invalid option ! try again')
        elif choice == '6':
            restaurant.show_payments()
            time.sleep(2)
        elif choice == '7':
            print('Exit, have a nice shift')
            play = False
        else:
            print('invalid option ! try again')


def create_menu():
    """Restaurant Menu with all food and drinks items"""

    menu = classes.Menu()
    menu.add_food(classes.MenuItem('Pizza', 9.50))
    menu.add_food(classes.MenuItem('Döner', 8.00))
    menu.add_food(classes.MenuItem('Pasta', 8.50))
    menu.add_food(classes.MenuItem('Lettuce Salad', 6.00, vegetarian=True))
    menu.add_food(classes.MenuItem('French Fries', 4.50, vegetarian=True))
    menu.add_drink(classes.MenuItem('Cola', 2.50))
    menu.add_drink(classes.MenuItem('Beer', 4.50))
    menu.add_drink(classes.MenuItem('Mojito', 6.50))
    menu.add_drink(classes.MenuItem('Sparkling Water', 4.50))
    menu.add_drink(classes.MenuItem('Still Water', 4.50))
    return menu


if __name__ == "__main__":
    main()
