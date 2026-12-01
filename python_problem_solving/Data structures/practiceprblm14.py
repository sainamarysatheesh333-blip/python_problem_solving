colors = ("red","blue","red","green","red")
choice = input("Enter a color: ")
count = 0
for c in colors:
    if c == choice:
        count = count + 1
print(choice, "appears", count, "times")