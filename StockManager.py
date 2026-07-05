def RecordStockArrival():
    try:
        item_id = input("Enter Item ID: ").strip()
        quantity = int(input("Enter Quantity Arrived: "))

        with open("inventory.csv", "r") as file:
            lines = file.readlines()

        updated = False
        new_lines = []

        for line in lines:
            data = line.strip().split(",")
            if data[0] == item_id:
                new_stock = int(data[3]) + quantity
                new_lines.append(f"{data[0]},{data[1]},{data[2]},{new_stock}\n")
                updated = True
            else:
                new_lines.append(line)

        if updated:
            with open("inventory.csv", "w") as file:
                file.writelines(new_lines)
            print("Stock updated successfully.")
        else:
            print("Item not found.")

    except ValueError:
        print("Quantity must be a number.")
    except FileNotFoundError:
        print("inventory.csv not found.")
    except Exception as e:
        print("Unexpected error:", e)


def ManageSupplierDetails():
    try:
        print("\n1. View Supplier")
        print("2. Add Supplier")
        print("3. Update Supplier")
        print("4. Delete Supplier")

        choice = int(input("Select an option (1-4): "))

        if choice == 1:
            supplier_id = input("Enter Supplier ID: ")

            supplier_found = False

            with open("suppliers.csv", "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if data[0] == supplier_id:
                        print("\nSupplier ID:", data[0])
                        print("Name:", data[1])
                        print("Contact:", data[2])
                        print("Unpaid Balance:", data[3])
                        supplier_found = True
                        break

            if not supplier_found:
                print("Supplier does not exist.")
                return

            print("\nItems supplied by this supplier:")
            item_found = False

            with open("inventory.csv", "r") as inv:
                for line in inv:
                    data = line.strip().split(",")
                    if data[2] == supplier_id:
                        print(f"- Item ID: {data[0]} | {data[1]} (Stock: {data[3]})")
                        item_found = True

            if not item_found:
                print("No items found for this supplier.")

        elif choice == 2:
            try:
                supplier_id = input("Enter Supplier ID: ")
                name = input("Enter Supplier Name: ")
                contact = input("Enter Contact Info: ")
                unpaid_balance = float(input("Enter Unpaid Balance: "))

                item_id = input("Enter Item ID supplied by this supplier: ")

                with open("inventory.csv", "r") as file:
                    inv_lines = file.readlines()

                item_exists = False
                new_inv_lines = []

                for line in inv_lines:
                    data = line.strip().split(",")
                    if data[0] == item_id:
                        new_inv_lines.append(
                            f"{data[0]},{data[1]},{supplier_id},{data[3]}\n"
                        )
                        item_exists = True
                    else:
                        new_inv_lines.append(line)

                if not item_exists:
                    print("Invalid Item ID. Supplier not added.")
                    return

                with open("inventory.csv", "w") as file:
                    file.writelines(new_inv_lines)

                with open("suppliers.csv", "a") as file:
                    file.write(f"{supplier_id},{name},{contact},{unpaid_balance},{item_id}\n")

                print("Supplier added and item linked successfully.")

            except ValueError:
                print("Unpaid balance must be a number.")

        elif choice == 3:
            supplier_id = input("Enter Supplier ID to update: ")

            with open("suppliers.csv", "r") as file:
                lines = file.readlines()

            updated = False
            new_lines = []

            for line in lines:
                data = line.strip().split(",")
                if data[0] == supplier_id:
                    try:
                        name = input("Enter New Name: ")
                        contact = input("Enter New Contact: ")
                        unpaid_balance = float(input("Enter New Unpaid Balance: "))
                        new_lines.append(
                            f"{supplier_id},{name},{contact},{unpaid_balance}\n"
                        )
                        updated = True
                    except ValueError:
                        print("Unpaid balance must be a number.")
                        return
                else:
                    new_lines.append(line)

            if updated:
                with open("suppliers.csv", "w") as file:
                    file.writelines(new_lines)
                print("Supplier updated.")
            else:
                print("Supplier not found.")

        elif choice == 4:
            supplier_id = input("Enter Supplier ID to delete: ")

            with open("suppliers.csv", "r") as file:
                lines = file.readlines()

            found = False
            with open("suppliers.csv", "w") as file:
                for line in lines:
                    if not line.startswith(supplier_id + ","):
                        file.write(line)
                    else:
                        found = True

            if found:
                print("Supplier deleted.")
            else:
                print("Supplier does not exist.")

        else:
            print("Invalid choice.")

    except ValueError:
        print("Invalid menu selection.")
    except FileNotFoundError:
        print("suppliers.csv or inventory.csv not found.")
    except Exception as e:
        print("Unexpected error:", e)


def GenerateRestockList():
    try:
        threshold = 10
        print("\n--- Restock Request List ---")

        with open("inventory.csv", "r") as file:
            lines = file.readlines()

        with open("restock_list.csv", "w") as restock:
            for line in lines:
                data = line.strip().split(",")
                if int(data[3]) < threshold:
                    print(f"{data[0]} - {data[1]} (Stock: {data[3]})")
                    restock.write(line)

        print("Restock request list generated.")

    except FileNotFoundError:
        print("inventory.csv not found.")
    except Exception as e:
        print("Unexpected error:", e)


def StockManagerMenu():
    while True:
        print("\n----- Stock Manager Menu -----")
        print("1. Record New Stock Arrival")
        print("2. Manage Supplier Details")
        print("3. Generate Restock Request List")
        print("4. Return to Main Menu")

        try:
            choice = int(input("Enter your choice (1-4): "))

            if choice == 1:
                RecordStockArrival()
            elif choice == 2:
                ManageSupplierDetails()
            elif choice == 3:
                GenerateRestockList()
            elif choice == 4:
                print("Returning to main menu...")
                return
            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a valid number.")


StockManagerMenu()
