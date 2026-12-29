def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[i]
    return arr

a=int(input("Enter No. Of elements :"))
arr=[]
for i in range(a):
    arr.append(int(input("Enter a Number:")))

print(bubble_sort(arr))