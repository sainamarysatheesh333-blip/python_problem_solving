count = 1
while count <= 10:
    print(count)
    count += 1

print()

count=2
while count <= 20:
    print(count)
    count += 2

print()

count=10
while count >= 1:
    print(count)
    count -=1

print()

count=1
sum=0
while count <=100:
    sum+=count
    count+=1
print(sum)

print()

n = int(input("Enter number:"))
count=1
while count <= 10:
    print(n, "X", count, "=", n*count)
    count+=1