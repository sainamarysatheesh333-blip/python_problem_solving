point = (int(input("Enter x: ")), int(input("Enter y: ")))
x, y = point
if x > 0 and y > 0:
    print("Point", point, "is in Quadrant 1")
elif x < 0 and y > 0:
    print("Point", point, "is in Quadrant 2")
elif x < 0 and y < 0:
        print("Point", point, "is in Quadrant 3")
elif x > 0 and y < 0:
    print("Point", point, "is in Quadrant 4")
else:
    print("Point", point, "is on an axis")