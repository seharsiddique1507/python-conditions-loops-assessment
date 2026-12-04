"""
Smart Pharmacy Inventory and Sales System
Processes medicine sales, tracks stock, and calculates daily revenue.
"""

def get_non_negative_number(prompt, allow_decimal=False):
    """Read a non-negative number; optionally accept decimal values."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value) if allow_decimal else int(raw_value)
            if value >= 0:
                return value
            print("Invalid input: value cannot be negative.")
        except ValueError:
            expected = "number" if allow_decimal else "whole number"
            print(f"Invalid input: enter a valid {expected}.")


def get_positive_count(prompt):
    """Read a whole number greater than zero."""
    while True:
        value = get_non_negative_number(prompt)
        if value > 0:
            return value
        print("Invalid input: enter at least 1.")


def get_medicine_name():
    """Read a non-empty medicine name."""
    while True:
        name = input("Enter medicine name: ").strip()
        if name:
            return name
        print("Invalid input: medicine name cannot be empty.")


def main():
    print("=" * 58)
    print("          SMART PHARMACY INVENTORY AND SALES SYSTEM")
    print("=" * 58)

    medicine_count = get_non_negative_number("How many medicines will you process? ")
    total_revenue = 0.0
    restock_count = 0

    # Process each medicine using the required for loop.
    for medicine_number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {medicine_number} of {medicine_count} ---")
        medicine_name = get_medicine_name()
        stock = get_non_negative_number("Enter available stock (units): ")
        price = get_non_negative_number("Enter price per unit (Rs.): ", allow_decimal=True)

        # Do not allow a sale quantity greater than the available stock.
        while True:
            quantity_sold = get_non_negative_number("Enter quantity sold (units): ")
            if quantity_sold <= stock:
                break
            print(f"Invalid sale: only {stock} unit(s) are available.")

        sale_amount = price * quantity_sold
        remaining_stock = stock - quantity_sold
        total_revenue += sale_amount  # Accumulator for daily revenue.

        print("\nMedicine Sale Summary")
        print(f"Medicine              : {medicine_name}")
        print(f"Quantity Sold         : {quantity_sold}")
        print(f"Sale Amount           : Rs. {sale_amount:,.2f}")
        print(f"Remaining Stock       : {remaining_stock}")

        if remaining_stock < 10:
            print("LOW-STOCK WARNING: Restock this medicine.")
            restock_count += 1  # Counter for medicines needing restock.
        else:
            print("Stock Status          : Sufficient stock")

    print("\n" + "=" * 58)
    print("                 DAILY PHARMACY REPORT")
    print("=" * 58)
    print(f"Medicines Processed   : {medicine_count}")
    print(f"Total Revenue         : Rs. {total_revenue:,.2f}")
    print(f"Medicines to Restock  : {restock_count}")
    print("=" * 58)


if __name__ == "__main__":
    main()
