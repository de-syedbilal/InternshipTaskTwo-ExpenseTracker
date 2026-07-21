total_expense = 0.0
while True:
    user_input = input("Enter expense amount (or 'quit'): ").strip().lower()

    if user_input == 'quit':
        break

    try:
        expense = float(user_input)
        
        if expense < 0:
            print("Please enter an amount:")
            continue

        total_expense += expense
        print(f"Current Total: ${total_expense:.2f}\n")

    except ValueError:
        print("Invalid input! Please enter a valid number or 'quit'.\n")

print(f"FINAL TOTAL AMOUNT SPENT: ${total_expense:.2f}")