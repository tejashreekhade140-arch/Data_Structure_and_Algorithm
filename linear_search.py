n=int(input("Enter no.of Elements:"))
arr=[]
for i in range(n):
    arr.append(int(input("Enter Elments:")))
key=int(input("Enter search Element:"))
for i in range(n):
    if arr[i]==key:
        print("Element Fount at index:",i)
        break
else:
    print("Element not Found")