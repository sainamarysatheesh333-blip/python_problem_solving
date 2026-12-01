amount = float(input("Enter the amount:"))
discount = float(amount * 10/100)
finalamount = float(amount - discount)

print("Discount:", discount)
print(f"Final amount: {finalamount:.2f}")