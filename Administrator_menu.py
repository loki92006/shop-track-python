def AddItem():
    try:
        item_id = input("Enter Item ID: ").strip()

        if item_id == "":
            print("Item ID cannot be empty.")
            return
        # Check if Item ID already exists
        try:
            with open("inventory.csv", "r") as file:
                for line in file:
                    if line.startswith(item_id + ","):
                        print("Item ID already exists. Please use a unique Item ID.")
                        return
        except FileNotFoundError:
            pass  # File may not exist yet

        name = input("Enter Item Name: ")
        price = float(input("Enter Price: "))
        stock = int(input("Enter Stock: "))

        with open("inventory.csv", "a") as file:
            file.write(f"{item_id},{name},{price},{stock}\n")

        print("Item added successfully.")

    except ValueError:
        print("Error: Price must be a number and stock must be an integer.")
    except Exception as e:
        print("Unexpected error:", e)

def RemoveItem():
    try:
        item_id = input("Enter Item ID to remove: ")

        with open("inventory.csv", "r") as file:
            lines = file.readlines()

        found = False
        with open("inventory.csv", "w") as file:
            for line in lines:
                if line.strip().startswith(item_id + ","):
                    found = True
                else:
                    file.write(line)

        if found:
            print("Item removed successfully.")
        else:
            print("Item not found.")

    except FileNotFoundError:
        print("Error: inventory.csv file not found.")
    except Exception as e:
        print("Unexpected error:", e)


def UpdateItem():
    try:
        item_id = input("Enter Item ID to update: ").strip()

        with open("inventory.csv", "r") as file:
            lines = file.readlines()

        updated = False
        new_lines = []

        for line in lines:
            data = line.strip().split(",")
            if data[0] == item_id:
                print(f"Current Name: {data[1]}, Current Price: {data[2]}, Current Stock: {data[3]}")
                new_price = float(input("Enter New Price: "))
                new_stock = int(input("Enter New Stock: "))
                new_lines.append(f"{data[0]},{data[1]},{new_price},{new_stock}\n")
                updated = True
            else:
                new_lines.append(line)

        if updated:
            with open("inventory.csv", "w") as file:
                file.writelines(new_lines)
            print("Item updated successfully.")
        else:
            print("Item not found.")

    except ValueError:
        print("Error: Price must be a number and stock must be an integer.")
    except FileNotFoundError:
        print("Error: inventory.csv file not found.")
    except Exception as e:
        print("Unexpected error:", e)

def GenerateStockReport():
    try:
        print("\n--- Inventory Stock Report ---")
        with open("inventory.csv", "r") as file:
            lines = file.readlines()

        if len(lines) < 1:
            print("Inventory is empty.")
            return

        print(f"{'ID':<6} {'Name':<15} {'Price':<10} {'Stock':<10}")
        print("-" * 45)

        for line in lines[:]:
            data = line.strip().split(",")
            print(f"{data[0]:<6} {data[1]:<15} {data[2]:<10} {data[3]:<10}")

    except FileNotFoundError:
        print("Error: inventory.csv file not found.")
    except Exception as e:
        print("Unexpected error:", e)

def AdministratorMenu():
    while True:
        print("----- Administrator Menu -----")
        print("1. Add inventory item")
        print("2. Remove inventory item")
        print("3. Update item price or stock level")
        print("4. Generate overall sales and stock report")
        print("5. Return to main menu")
        try:
            Choice = int(input("Please select an option (1-5): "))
            if Choice == 1:
                AddItem()
            elif Choice == 2:
                RemoveItem()
            elif Choice == 3:
                UpdateItem()
            elif Choice == 4:
                GenerateStockReport()
            elif Choice == 5:
                print("Returning to main menu...")
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
        except ValueError:
            print("Error: Please enter a numeric value only.")

AdministratorMenu()
