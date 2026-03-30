list1 = [1, 2, 3, 4, 5, 1]
list2 = [2, 3, 5, 7, 8]

# Use set to remove duplicates and perform union
result = list(set(list1) | set(list2))

print(result)
