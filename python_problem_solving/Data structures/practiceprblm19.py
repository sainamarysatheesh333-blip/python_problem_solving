prices = {"apple": 30,"banana": 10,"mango": 50}
fruit = input("Enter fruit name: ")
if fruit in prices:
    qty = int(input("Enter quantity: "))
    bill = prices[fruit] * qty
    print("Total bill:", bill)
else:
    print("Sorry, we do not sell", fruit)