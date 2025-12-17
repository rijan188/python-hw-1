numbers = []

for i in range(5):
    n = int(input("Enter a number: "))
    numbers.append(n)

sorted_numbers = sorted(numbers)
print("Sorted list:", sorted_numbers)