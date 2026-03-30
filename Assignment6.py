num1 = [23, 45, 67, 78, 89, 34]
num2 = [34, 89, 55, 56, 39, 67]

# Use set intersection to get common unique items
common = list(set(num1) & set(num2))

# Sort the result
common.sort()

print(common)
