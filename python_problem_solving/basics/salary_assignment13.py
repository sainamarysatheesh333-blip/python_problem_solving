basic = float(input("Enter your basic pay amount:"))
HRA = basic * 20/100
tax = basic * 10/100
takehome = basic + HRA - tax

print("HRA:", HRA)
print("Tax:", tax)
print("Takehome salary:", takehome)