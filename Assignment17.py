# Original tuple
test_tuple = (1, 5, 7, 8, 10)

# Resultant list to store the output
res = []

# Loop through the tuple
for i in range(len(test_tuple)):
    if i == 0:
        res.append(test_tuple[i] * test_tuple[i + 1])
    elif i == len(test_tuple) - 1:
        res.append(test_tuple[i] * test_tuple[i - 1])
    else:
        res.append(test_tuple[i] * test_tuple[i - 1] + test_tuple[i] * test_tuple[i + 1])

# Convert to tuple if needed
result_tuple = tuple(res)

print(result_tuple)
