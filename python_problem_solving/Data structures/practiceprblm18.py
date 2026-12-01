scores = {"Amit": 82,"Priya": 45,"Rahul": 67}
for name in scores:
    if scores[name] >= 50:
        print(name,"Pass")
    else:
        print(name,"Fail")