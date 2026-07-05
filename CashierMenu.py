def process_sale():
    try:
        sale_id = input("Enter Sale ID: ")

        # Check if Sale_id already exists
        try:
            with open("sales.csv", "r") as file:
                for line in file:
                    if line.startswith(sale_id + ","):
                        print("Sale ID already exists. Use a unique Sale ID.")
                        return
        except FileNotFoundError:
            pass  # sales.csv may not exist yet

        date = input("Enter date (YYYY-MM-DD): ")
        item_id = input("Enter Item ID: ")
        quantity = int(input("Enter quantity: "))

        with open("inventory.csv", "r") as file:
            inventory = file.readlines()

        updated_inventory = []
        item_found = False

        for line in inventory:
            data = line.strip().split(",")

            if data[0] == item_id:
                item_found = True
                name = data[1]
                price = float(data[2])
                stock = int(data[3])

                if quantity > stock:
                    print("Insufficient stock.")
                    return

                data[3] = str(stock - quantity)
                total = price * quantity

                with open("sales.csv", "a") as sales:
                    sales.write(f"{sale_id},{date},{item_id},{name},{quantity},{total}\n")

            updated_inventory.append(",".join(data) + "\n")

        if not item_found:
            print("Item not found.")
            return

        with open("inventory.csv", "w") as file:
            file.writelines(updated_inventory)

        print(f"Sale completed successfully. Total: {total:.2f}")

    except ValueError:
        print("Invalid quantity entered.")
    except FileNotFoundError:
        print("inventory.csv file not found.")
    except Exception as e:
        print("Unexpected error:", e)

def generate_receipt():
    try:
        sale_id = input("Enter Sale ID to generate receipt: ")

        with open("sales.csv", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[0] == sale_id:
                    sale_id, date, item_id, name, qty, total = data

                    print("\n----- SALES RECEIPT -----")
                    print(f"Sale ID   : {sale_id}")
                    print(f"Date      : {date}")
                    print(f"Item ID   : {item_id}")
                    print(f"Item Name : {name}")
                    print(f"Quantity  : {qty}")
                    print(f"Total     : {float(total):.2f}")
                    print("-------------------------")
                    return

        print("Sale ID not found.")

    except FileNotFoundError:
        print("sales.csv file not found.")
    except Exception as e:
        print("Unexpected error:", e)

def refund_transaction():
    try:
        sale_id = input("Enter Sale ID to refund: ")

        # Read all sales to see if the sale_id exist
        with open("sales.csv", "r") as file:
            sales = file.readlines()

        updated_sales = []
        refund_data = None

        # Find the sale to refund
        for line in sales:
            data = line.strip().split(",")

            if data[0] == sale_id:
                refund_data = data
            else:
                updated_sales.append(line)

        if refund_data is None:
            print("Sale ID not found.")
            return

        _, _, item_id, _, qty, _ = refund_data
        qty = int(qty)

        # Read inventory
        with open("inventory.csv", "r") as file:
            inventory = file.readlines()

        updated_inventory = []

        # Restore stock
        for line in inventory:
            data = line.strip().split(",")
            if data[0] == item_id:
                data[3] = str(int(data[3]) + qty)
            updated_inventory.append(",".join(data) + "\n")

        # Write updated inventory
        with open("inventory.csv", "w") as file:
            file.writelines(updated_inventory)

        # Write updated sales (sale removed)
        with open("sales.csv", "w") as file:
            file.writelines(updated_sales)

        print("Refund processed successfully.")

    except FileNotFoundError:
        print("Required file not found.")
    except ValueError:
        print("Invalid data in file.")
    except Exception as e:
        print("Unexpected error:", e)



def CashierMenu():
    while True:
        print("\n----- Cashier Menu -----")
        print("1. Process sales transaction")
        print("2. Generate sales receipt")
        print("3. Refund / Return transaction")
        print("4. Return to main menu")

        try:
            choice = int(input("Select an option (1-4): "))

            if choice == 1:
                process_sale()
            elif choice == 2:
                generate_receipt()
            elif choice == 3:
                refund_transaction()
            elif choice == 4:
                print("Returning to main menu...")
                return
            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a valid number.")
CashierMenu()