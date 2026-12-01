phone_book = {"Ravi": "9876543210","Priya": "9123456780","Amit": "9988776655"}
name = input("Enter a name: ")
if name in phone_book:
    print("Number:", phone_book[name])
else:
    print("Not found")