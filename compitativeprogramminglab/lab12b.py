n = int(input("Enter the no of cars:"))
arr = list(map(int,input("Enter the speed of cars:")))
d = int(input("Enter the distance:"))
min = arr[0]
for i in range(1,len(arr)):
    if(arr[i]<min):
        min = arr[i]
    print(min/d)