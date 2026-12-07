import csv
import os
import math

VALID_MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def get_valid_year():
    while True:
        year = input("Enter year: ")
        if len(year) == 4 and year.isdigit():
            print ("Valid input")
            return year
        print("Invalid input. Please enter a 4-digit year.")

def get_valid_month():
    while True:
        month = input("Enter month: ")
        if month in VALID_MONTHS:
                print("Valid month")
                return month
        print("Invalid month. Please enter a full month name.")

def get_valid_cost(prompt):
    while True:
        cost = input(prompt)
        try:
            value = float(cost)

            if math.isnan(value) or math.isinf(value):
                print("Invalid input. Please enter a valid number.")
                continue
            
            if value < 0:
                print("Invalid input. Please enter a non-negative number.")
                continue
            else:
                print("Valid input")
                return cost
        except ValueError:
            print("Invalid input. Please enter a valid number.")

while True:
    print("Utility Bill Analyzer")
    print()
    print("1. Add Bill")
    print("2. View Report")
    print("3. Edit Bill")
    print("4. Delete Bill")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Add Bill Selected")

        year = get_valid_year()
        month = get_valid_month()

        file_exists = os.path.exists("bills.csv")
        duplicate_found = False

        if file_exists:
            with open("bills.csv", "r") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["Year"] == year and row["Month"] == month:
                        duplicate_found = True

        if duplicate_found:
            print(f"A bill already exists for {month} {year}")
            print("Record was not saved.")
        else:

            electricity_cost = get_valid_cost("Enter electricity cost: ")
            water_cost = get_valid_cost("Enter water cost: ")

            with open("bills.csv", "a") as file:
                if not file_exists:
                    file.write("Year,Month,ElectricityCost,WaterCost\n")
                file.write(f"{year},{month},{electricity_cost},{water_cost}\n")
            print("Bill saved successfully.")

    elif choice == "2":
        print("View Report selected")

        bills = []
        if not os.path.exists("bills.csv"):
            print("No bill data found yet.")
        else:
            with open("bills.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    bills.append(row)

        if bills:
            print("Utility Bill Analyzer")
            print("UTILITY BILL REPORT")
            print("-------------------")
            print()
            print(f"Records Analyzed: {len(bills)}")
            print()

            total_electricity = 0
            for bill in bills:
                total_electricity += float(bill["ElectricityCost"])
            print(f"Total Electricity Cost: {total_electricity:.2f}")

            total_water = 0
            for bill in bills:
                total_water += float(bill["WaterCost"])
            print(f"Total Water Cost: {total_water:.2f}")

            combined_total = total_electricity + total_water
            print(f"Total Utility Cost: {combined_total:.2f}")

            average_electricity = total_electricity / len(bills)
            print(f"Average Electricity Cost: {average_electricity:.2f}")

            average_water = total_water / len(bills)
            print(f"Average Water Cost: {average_water:.2f}")

            average_combined = combined_total / len(bills)
            print(f"Average Utility Cost: {average_combined:.2f}")

            highest_month = bills[0]["Month"]
            highest_cost = float(bills[0]["ElectricityCost"]) + float(bills[0]["WaterCost"])

            lowest_month = bills[0]["Month"]
            lowest_cost = float(bills[0]["ElectricityCost"]) + float(bills[0]["WaterCost"])

            highest_year = bills[0]["Year"]
            lowest_year = bills[0]["Year"]

            year_totals = {}

            for bill in bills:
                monthly_total = float(bill["ElectricityCost"]) + float(bill["WaterCost"])

                if bill["Year"] not in year_totals:
                    year_totals[bill["Year"]] = 0
                year_totals[bill["Year"]] += monthly_total

                if monthly_total > highest_cost:
                    highest_cost = monthly_total
                    highest_month = bill["Month"]
                    highest_year = bill["Year"]

                if monthly_total < lowest_cost:
                    lowest_cost = monthly_total
                    lowest_month = bill["Month"]
                    lowest_year = bill["Year"]

            print()
            print("YEARLY TOTALS")
            print("-------------------")

            for year, total in year_totals.items():
                print(f"{year}: {total:.2f}")

            print()
            print(f"Highest Expense Month: {highest_month} {highest_year} ({highest_cost:.2f})")
            print(f"Lowest Expense Month: {lowest_month} {lowest_year} ({lowest_cost:.2f})")
            print()
            print("-------------------")
            print("End of Report")
        else:
            print("No bills found.")

    elif choice == "3":
        print("Edit Bill selected")

        year = get_valid_year()
        month = get_valid_month()
        bill_found = False
        bills = []

        if not os.path.exists("bills.csv"):
            print("No bill data found yet.")

        else:
            with open("bills.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    bills.append(row)

        for row in bills:
            if row["Year"] == year and row["Month"] == month:
                bill_found = True

                print("\nBill found.")
                print(f"Electricity Cost: {row['ElectricityCost']}")
                print(f"Water Cost: {row['WaterCost']}")
                print("-----------------------")

                new_electricity = get_valid_cost("Enter new electricity cost: ")
                new_water = get_valid_cost("Enter new water cost: ")
                row["ElectricityCost"] = new_electricity
                row["WaterCost"] = new_water

                with open("bills.csv", "w", newline="") as file:
                    writer = csv.DictWriter(file, fieldnames=["Year", "Month", "ElectricityCost", "WaterCost"])
                    writer.writeheader()
                    writer.writerows(bills)

                print("Bill saved successfully.")
                break

        if not bill_found:
            print("No matching bill found.")

    elif choice == "4":
        print("Delete Bill selected")
        print("------------------------")
        print()

        year = get_valid_year()
        month = get_valid_month()
        bill_found = False
        bills = []

        if not os.path.exists("bills.csv"):
            print("No bill data found yet.")
        else:
            with open("bills.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    bills.append(row)

        for row in bills:
            if row["Year"] == year and row["Month"] == month:
                bill_found = True

                print("\nBill found.")
                print("-----------------------")
                print(f"Electricity Cost: {row['ElectricityCost']}")
                print(f"Water Cost: {row['WaterCost']}")
                print("-----------------------")

                confirm = input("Delete this bill? (y/n): ")
                if confirm.lower() == "y":
                    bills.remove(row)

                    with open("bills.csv", "w", newline="") as file:
                        writer = csv.DictWriter(file, fieldnames=["Year", "Month", "ElectricityCost", "WaterCost"])
                        writer.writeheader()
                        writer.writerows(bills)

                    print("-----------------------")
                    print("Bill deleted successfully.")
                    break
                else:
                    print("Deletion cancelled.")
                    print("-----------------------")
                    break

        if not bill_found:
            print("No matching bill found.")
        
    elif choice == "5":
        print("Goodbye!")
        break
    
    else:
        print("Invalid option")