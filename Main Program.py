from Administrator_menu import AdministratorMenu
from CashierMenu import CashierMenu
from Accountant_Menu import AccountantMenu
from StockManager import StockManagerMenu


print("-------Welcome to Shop Track inventory and sales management system-------")
Exit = False
while not (Exit):
    Choice = int(input("----Select Role:----"))
    print("1. Administrator")
    print("2. Cashier")
    print("3. Accountant")
    print("4. Exit")
    if Choice == 1:
        AdministratorMenu()
    elif Choice == 2:
        CashierMenu()
    elif Choice == 3:
        AccountantMenu()
    elif Choice == 4:
        StockManagerMenu()
    elif Choice == 5:
        Exit = True
        print("Thank you for using the program")
    else:
        print("please select a valid role")

