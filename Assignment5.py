lst = [2, 4, 6, 10, 1]
result = []

for i in range(len(lst)):
    current = lst[i]
    total = 0
    for num in lst:
        if num >= current:
            total += num
    result.append(total)

print(result)