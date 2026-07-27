import csv

def monthly_summary():
    month = input("Enter month(MM-YYYY): ")

    total =0
    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0][3:] == month:
                total += float(row[2])

    print(f"\nTotal Expense in {month} = {total}")


def category_summary():
    summary = {}

    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[2])

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    print("\nCategory Summary")
    for category, amount in summary.items():
        print(category, ":" , amount)

