
arr = [0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]

n = len(arr)

buckets = [[] for i in range(n)]

for num in arr:
    index = int(num * n)
    buckets[index].append(num)

for bucket in buckets:
    bucket.sort()

result = []

for bucket in buckets:
    result.extend(bucket)

print("Sorted Array:", result)
