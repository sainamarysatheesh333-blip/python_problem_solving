n = int(input("Enter number of items: "))
shopping = []
for i in range(n):
    item = input("Enter your item: ")
    shopping.append(item)
print("Your shopping list: ",shopping)
print("Total items: ",len(shopping))