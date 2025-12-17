price = float(input("Enter original price: "))
discount = float(input("Enter discount %: "))
tax = float(input("Enter tax %: "))

price_after_discount = price - (price * discount / 100)
final_price = price_after_discount + (price_after_discount * tax / 100)

print("Final price:", final_price)
