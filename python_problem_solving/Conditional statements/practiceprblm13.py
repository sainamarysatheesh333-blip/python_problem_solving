days = ("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
num = int(input("Enter a number (1-7): "))
if num >=1 and num<=7:
    print(days[num-1])
else:
    print("Invalid syntax")