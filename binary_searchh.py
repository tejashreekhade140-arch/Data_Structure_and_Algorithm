def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif key>arr[mid]:
            low=mid+1
        else:
            high=mid-1
    return -1
a=int(input("Enter no.of elements:"))
arr=[]

for i in range(a):
    arr.append(int(input("Enter a Element:")))

arr.sort()
key=int(input("Enter a key element:"))
print(binary_search(arr,key))
