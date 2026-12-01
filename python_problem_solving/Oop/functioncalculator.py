class calculator:
    def __init__(self):
        self.a = float(input("Enter first number: "))
        self.b = float(input("Enter second number: "))


    def sum (self):
        sum = self.a + self.b
        print(sum)

    def sub (self):
        sub = self.a - self.b
        print(sub)

    def mul (self):
        mul = self.a*self.b
        print(mul)

    def div (self):
        div = self.a/self.b
        print(div)

cal = calculator()
   
cal.sum()
cal.sub()
cal.mul()
cal.div()