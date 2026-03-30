list1 = [{'hi', 'bye'}, {'Geeks', 'forGeeks'}, ('a', 'b'), ['hi', 'bye'], ['a', 'b']]

# Counters
count_list = 0
count_set = 0
count_tuple = 0

# Iterate and check types
for item in list1:
    if isinstance(item, list):
        count_list += 1
    elif isinstance(item, set):
        count_set += 1
    elif isinstance(item, tuple):
        count_tuple += 1

# Output
print("List -", count_list)
print("Set -", count_set)
print("Tuples -", count_tuple)