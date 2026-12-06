print("PERSONAL EXPENSE TRACKER")

expenses = []
total = 0

n = int(input("How many expenses do you want to enter? "))

for i in range(n):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expenses.append((name, amount))
    total = total + amount

print("\n----- EXPENSE REPORT -----")

for name, amount in expenses:
    print(name, ":", amount)

print("--------------------------")
print("Total Expenses:", total)

if total > 5000:
    print("Budget Alert: You spent more than 5000!")
else:
    print("Good! You are within your budget.")