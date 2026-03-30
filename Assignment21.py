# Input
ar1 = [1, 5, 10, 20, 40, 80]
ar2 = [6, 7, 20, 80, 100]
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]

# Convert to sets and find intersection
common_elements = list(set(ar1) & set(ar2) & set(ar3))

print("Output:", common_elements)
