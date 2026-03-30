from collections import defaultdict

# Sample input
test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)]

# Dictionary to group by the first element
temp = defaultdict(list)

# Grouping tuples
for tpl in test_list:
    temp[tpl[0]].extend(tpl[1:])

# Creating the result list
res = [(key, *values) for key, values in temp.items()]

print(res)