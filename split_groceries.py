#!/usr/bin/env python3
"""Simple CLI tool to split grocery costs between two people."""

def get_line_items(person_number: int) -> float:
    """Prompt for line items for the given person and return the total.

    The user can enter one amount per line. An empty line finishes input.
    """
    total = 0.0
    while True:
        entry = input(f"Enter price for person {person_number} item (blank to finish): ")
        if not entry:
            break
        try:
            total += float(entry)
        except ValueError:
            print("Invalid number, try again.")
    return total

def main():
    """Prompt for bill details and report how much the non-payer owes."""
    payer = input("Who paid the total bill? (1 or 2): ")
    while payer not in {"1", "2"}:
        payer = input("Please enter 1 or 2: ")

    total_bill = None
    while total_bill is None:
        try:
            total_bill = float(input("Total bill amount: "))
        except ValueError:
            print("Invalid number, try again.")

    p1_total = get_line_items(1)
    p2_total = get_line_items(2)

    shared = total_bill - p1_total - p2_total
    if shared < 0:
        print("Warning: line items exceed total bill.")
    shared_each = shared / 2

    p1_share = p1_total + shared_each
    p2_share = p2_total + shared_each

    if payer == "1":
        print(f"Person 2 owes Person 1: ${p2_share:.2f}")
    else:
        print(f"Person 1 owes Person 2: ${p1_share:.2f}")

if __name__ == "__main__":
    main()
