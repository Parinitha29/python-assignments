# Input
test_dict = {"CampusX": [5, 7, 9, 4, 0], "is": [6, 7, 4, 3, 3], "Best": [9, 9, 6, 5, 5]}

# Find the key with max unique values
max_key = max(test_dict, key=lambda k: len(set(test_dict[k])))

print(max_key)
