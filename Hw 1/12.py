nums = []

for i in range(7):
    nums.append(int(input("Enter number: ")))

average = sum(nums) / len(nums)

even_nums = []
greater_than_avg = []

for n in nums:
    if n % 2 == 0:
        even_nums.append(n)
    if n > average:
        greater_than_avg.append(n)

print("All numbers:", nums)
print("Even numbers:", even_nums)
print("Numbers greater than average:", greater_than_avg)