    """
    balances = {member: 0 for member in data["members"]}

    for expense in data["expenses"]:
        payer = expense["paid_by"]
        total = expense["total_paise"]

        if payer not in balances:
            balances[payer] = 0

        balances[payer] += total

        for member, share in expense["shares"].items():
            if member not in balances:
                balances[member] = 0
            balances[member] -= share

    return balances


def show_balances(data):
    """Display the net amount each member should receive or pay."""
    if not data["members"]:
        print("Add members first.")
        return

    balances = calculate_balances(data)

    print("\nCURRENT BALANCES")
    for member, balance in balances.items():
        if balance > 0:
            print(f"{member} should receive {format_money(balance)}")
        elif balance < 0:
            print(f"{member} should pay {format_money(-balance)}")
        else:
            print(f"{member} is settled up.")


def simplify_settlements(data):
    """
    Use a greedy method to reduce the number of payments.

    The largest debtor pays the largest creditor first. Repeat until
    everyone is settled or all balances are zero.
    """
    balances = calculate_balances(data)

    creditors = [
        [member, amount]
        for member, amount in balances.items()
        if amount > 0
    ]
    debtors = [
        [member, -amount]
        for member, amount in balances.items()
        if amount < 0
    ]

    if not creditors and not debtors:
        print("Everyone is already settled up.")
        return

    creditors.sort(key=lambda item: item[1], reverse=True)
    debtors.sort(key=lambda item: item[1], reverse=True)

    payments = []
    creditor_index = 0
    debtor_index = 0

    while creditor_index < len(creditors) and debtor_index < len(debtors):
        creditor, amount_to_receive = creditors[creditor_index]
        debtor, amount_to_pay = debtors[debtor_index]

        payment = min(amount_to_receive, amount_to_pay)
        payments.append((debtor, creditor, payment))

        creditors[creditor_index][1] -= payment
        debtors[debtor_index][1] -= payment

        if creditors[creditor_index][1] == 0:
            creditor_index += 1

        if debtors[debtor_index][1] == 0:
            debtor_index += 1

    print("\nSIMPLIFIED SETTLEMENTS")
    print("Follow these payments to settle the group:")

    for debtor, creditor, amount in payments:
        print(f"{debtor} pays {creditor}: {format_money(amount)}")


def main():
    """Display the menu and run the application."""
    data = load_data()

    print("=" * 45)
    print("          SMART EXPENSE SPLITTER")
    print("=" * 45)

    while True:
        print("\nMAIN MENU")
        print("1. Add group member")
        print("2. View group members")
        print("3. Add an expense")
        print("4. View expense history")
        print("5. View balances")
        print("6. Simplify settlements")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            add_member(data)
        elif choice == "2":
            show_members(data)
        elif choice == "3":
            add_expense(data)
        elif choice == "4":
            show_expenses(data)
        elif choice == "5":
            show_balances(data)
        elif choice == "6":
            simplify_settlements(data)
        elif choice == "7":
            save_data(data)
            print("Your data has been saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
