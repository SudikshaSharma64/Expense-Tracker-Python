import csv

from database import *


try:
    with open("expenses.csv","x", newline="")as file:
        writer = csv.writer(file)
        writer.writerow(["Date","Category","Amount","Description"])
except FileExistsError:
    pass

def add_expense():
    from datetime import datetime
    while True:
        date = input("Enter Date (DD-MM-YYYY): ")
        try:
            datetime.strptime(date,"%d-%m-%Y")
            break
        except ValueError:
            print("Invalid date format.")
    
    while True:
        try:
            amount = float(input("Enter Amount: "))
            break
        except ValueError:
            print("Please enter a valid number.")
    category = input("Enter Category: ")
    description = input("Enter discription: ")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense Added Successfully!")

def view_expenses():
    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        print("\n{:<12} {:<12} {:<10} {:<20}".format("Date", "Category", "Amount", "Description"))
        print("-" * 58)
        next(reader)
        for row in reader:
            print("{:<12} {:<12} {:<10} {:<20}".format(row[0], row[1], row[2], row[3]))

def total_expense():
    total = 0

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[2])

    print(f"\nTotal Expense = {total}")

def search_category():
    category = input("Enter Category: ").lower()

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        found  = False
        print("\nDate     Category     Amount     Description")
        print("-" * 55)

        for row in reader:
            if row[1].lower() == category:
                print("{:<12} {:<12} {:<10} {:<20}".format(row[0], row[1], row[2], row[3]))
                found = True

        if not found:
            print("No Expense found.")

def search_date():
    date = input("Enter Date (DD-MM-YYYY): ")
    with open("expenses.csv", "r")as file:
        reader = csv.reader(file)
        next(reader)
        found = False
        print("\nDate     Category     Amount     Description")
        print("-" * 55)

        for row in reader:
            if row[0] == date:
                print("{:<12} {:<12} {:<10} {:<20}".format(row[0], row[1], row[2] ,row[3]))
                found = True

        if not found:
            print("No Expense found.")

def delete_expense():
    date = input("Enter Date of expense to delete: ")
    rows = []

    with open("expenses.csv", "r")as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] != date:
                rows.append(row)

    with open("expenses.csv", "w", newline ="")as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Expense deleted successfully!")


while True:
    print("\nExpense Tracker")
    print("1. Add Expanse")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Search by Category")
    print("5. Search by Date")
    print("6. Delete Expense")
    print("7. Monthly Summary")
    print("8. Category Summary")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        search_category()
    elif choice == "5":
        search_date()
    elif choice == "6":
        delete_expense()
    elif choice == "7":
        monthly_summary()
    elif choice == "8":
        category_summary()
    elif choice == "9":
        print("Thank You")
    else:
        print("Invalid Choice")