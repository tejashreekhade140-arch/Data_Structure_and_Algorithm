
import math

arr = [10, 20, 30, 40, 50, 60, 70, 80]

target = 50

n = len(arr)
step = int(math.sqrt(n))

prev = 0

while arr[min(step, n)-1] < target:

    prev = step
    step += int(math.sqrt(n))

    if prev >= n:
        print("Element Not Found")
        break

else:
    while arr[prev] < target:
        prev += 1

        if prev == min(step, n):
            break

    if prev < n and arr[prev] == target:
        print("Element Found at Index:", prev)
    else:
        print("Element Not Found")
