def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivote=arr[-1]
    left=[]
    right=[]
    for i in range (len(arr)-1):
        if arr[i]<=pivote:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left)+[pivote]+quick_sort(right)

arr=[23,45,12,76,98,23,17]
print(quick_sort(arr))