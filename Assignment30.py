# Input
test_dict = {'c': [3], 'b': [12, 10], 'a': [19, 4]}

# Sort dictionary keys and values
res = {k: sorted(v) for k, v in sorted(test_dict.items())}

print(res)
