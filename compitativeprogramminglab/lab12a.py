n = int(input())
arr =[]
for i in range(n):
    ele = int(input())
    arr.append(ele)
min = arr[0]
for i in range(len(arr)):
    if arr[i]<min:
        min = arr[i]
print(min)
