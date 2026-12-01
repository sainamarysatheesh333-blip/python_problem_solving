a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter an operator(+,-,*,/): ")

if op == "+":
    print("Result =", a+b)
elif op == "-":
    print("Result =", a-b)
elif op == "*":
    print("Result =", a*b)
elif op == "/":
    if b == 0:
        print("Cannot divide by zero")
    else:
        print("Result =", a/b)
else:
    print("Invalid operator")