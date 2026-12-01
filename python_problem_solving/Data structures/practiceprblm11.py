prices = [120, 80, 250, 50]
total = 0
for p in prices:
    total = total + p
average = total/len(prices)
print("Total: ",total)
print("Average: ",average)