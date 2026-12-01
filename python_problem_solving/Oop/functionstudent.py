class student:
    collegename = "ADYPU"                       #class attribute
    def __init__(self,name,marks):              #constructor
        self.name = name                        #instance/object attribute
        self.marks = marks

    def display(self):
        print ("Student name: ", self.name)
        print ("Student marks: ", self.marks)
    
c = student.collegename
print(c)

std1 = student("Saina", 50)                     #object
std1.display()
std2 = student("Sakshi", 49)
std2.display()
std3 = student("Aishwarya", 48)
std3.display()