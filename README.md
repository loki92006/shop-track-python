# Shop Track — Inventory & Sales Management System (Python)

A console-based inventory and sales management system written in Python, developed as coursework for the **Python Programming** module at Asia Pacific University (APU), Malaysia.

## Features

The system supports four user roles, each with a dedicated menu:

- **Administrator** — manage users and system records
- **Cashier** — record sales and payments
- **Accountant** — review payments and financial records
- **Stock Manager** — record stock arrivals, update inventory, manage suppliers

All data (inventory, sales, payments, suppliers) is stored persistently in CSV files.

## Project Structure

| File | Purpose |
|---|---|
| `Main Program.py` | Entry point and role selection menu |
| `Administrator_menu.py` | Administrator role module |
| `CashierMenu.py` | Cashier role module |
| `Accountant_Menu.py` | Accountant role module |
| `StockManager.py` | Stock manager role module |
| `inventory.csv`, `sales.csv`, `payments.csv`, `suppliers.csv` | Data files |

## How to Run

Requires Python 3. No external libraries needed.

```bash
python "Main Program.py"
```

## What I Learned

- Organising a Python program into modules by responsibility
- Reading and writing CSV files for data persistence
- Exception handling (`try`/`except`) for robust user input
- Building menu-driven, role-based console applications
