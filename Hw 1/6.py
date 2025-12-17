food = float(input("Food expense: "))
rent = float(input("Rent expense: "))
travel = float(input("Travel expense: "))
shopping = float(input("Shopping expense: "))
other = float(input("Other expense: "))

total = food + rent + travel + shopping + other
average = total / 5

print("Total Expense:", total)
print("Average Expense:", average)
