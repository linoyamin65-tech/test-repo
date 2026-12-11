while True:
    item = input("Expense item (or 'done') :").strip()
    if item.lower() == "done":
        break
    try:
        cost = int(input("Cost in KES:"))
        with open("expenses.txt", "a") as file:
            file.write(f"{item}: {cost} KES\n")
        print("Saved!")
    except ValueError:
        print("Please enter numbers only for cost.")

print("\n---Your Saved Expenses ---")
try:
    with open("expenses.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("No expenses recorded yet.")
