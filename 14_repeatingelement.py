def first_repeating(arr):
    seen = set()
    for i, num in enumerate(arr):
        if (num in seen):
            return num
        seen.add(num)
    return -1

arr = [10, 5, 3, 4, 3, 5, 6]
print(first_repeating(arr))
