# Input
arr = [
    [1, 2, 2, 4, 3, 6],
    [5, 1, 3, 4],
    [9, 5, 7, 1],
    [2, 4, 1, 3]
]

# Use set to collect all unique values
union_set = set()
for sublist in arr:
    union_set.update(sublist)

# Convert to sorted list (optional)
print("Output:", sorted(union_set))
