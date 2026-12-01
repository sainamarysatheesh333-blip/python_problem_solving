class dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def bark (self):
        print("Say Hello", self.name)

d = dog("Sheru", 5)
d.bark()