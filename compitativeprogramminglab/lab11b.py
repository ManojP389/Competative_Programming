n = int(input("Enter the no of products:"))
items = list(map(int,input("Enter the product prices:").split()))
items1 = list(map(int,input("Enter the product prices:").split()))
sum = 0

for i in items:
    for j in items1:
        sum += i*j

print(sum)
