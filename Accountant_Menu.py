def RecordPayment():
    try:
        payment_id = input("Enter Payment ID: ").strip()


        if payment_id == "":
            print("Payment ID cannot be empty.")
            return


        try:
            with open("payments.csv", "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if data[0] == payment_id:
                        print("Payment ID already exists. Please use a unique ID.")
                        return
        except FileNotFoundError:
            pass

        payer_name = input("Enter Payer Name: ").strip()
        if payer_name == "":
            print("Payer name cannot be empty.")
            return

        amount = float(input("Enter Amount: "))
        payment_type = input("Enter Type (Supplier/Customer): ").strip()

        if payment_type not in ["Supplier", "Customer"]:
            print("Invalid payment type.")
            return

        with open("payments.csv", "a") as file:
            file.write(f"{payment_id},{payer_name},{amount},{payment_type}\n")

        print("Payment recorded successfully.")

    except ValueError:
        print("Amount must be numeric.")
    except Exception as e:
        print("Unexpected error:", e)

def GenerateFinancialReport():
    try:
        total_sales = 0
        total_payments = 0

        try:
            with open("payments.csv", "r") as file:
                for line in file:
                    data = line.strip().split(",")

                    if len(data) < 4:
                        continue

                    amount = float(data[2])
                    payment_type = data[3]

                    if payment_type == "Customer":
                        total_sales += amount
                    elif payment_type == "Supplier":
                        total_payments += amount

        except FileNotFoundError:
            print("No payment records found.")
            return

        print("\n--- Financial Report ---")
        print("Total Sales    :", total_sales)
        print("Total Payments :", total_payments)
        print("Profit / Loss  :", total_sales - total_payments)

    except ValueError:
        print("Invalid amount found in payment records.")
    except Exception as e:
        print("Unexpected error:", e)

def TrackUnpaidBalances():
    try:
        print("\n--- Unpaid Supplier Balances ---")
        print(f"{'Supplier':<15} {'Balance Due':<10}")
        print("-" * 30)

        with open("suppliers.csv", "r") as suppliers:
            for supplier in suppliers:
                supplier_data = supplier.strip().split(",")
                supplier_name = supplier_data[1]
                balance_due = float(supplier_data[-1])

                if balance_due > 0:
                    print(f"{supplier_name:<15} {balance_due:<10}")

    except FileNotFoundError:
        print("suppliers.csv not found.")
    except Exception as e:
        print("Unexpected error:", e)

def AccountantMenu():
    while True:
        print("\nAccountant Menu:")
        print("1. Record Supplier/Customer Payment")
        print("2. Generate Daily/Monthly Financial Report")
        print("3. Track Unpaid Supplier Balances")
        print("4. Return to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            RecordPayment()

        elif choice == "2":
            GenerateFinancialReport()

        elif choice == "3":
            TrackUnpaidBalances()

        elif choice == "4":
            return

        else:
            print("Invalid choice.")


AccountantMenu()
