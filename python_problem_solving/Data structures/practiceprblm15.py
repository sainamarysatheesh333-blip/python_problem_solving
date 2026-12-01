temps = (31, 28, 35, 30, 26, 33, 29)
print("Highest:", max(temps))
print("Lowest:", min(temps))

hot = 0
for t in temps:
    if t > 30:
        hot = hot + 1
print("Hot days:", hot)