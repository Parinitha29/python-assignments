# Input
test_list = ["DataScience", 3, "is", 8]
key_list = ["name", "id"]

# Convert to list of dictionaries
res = [dict(zip(key_list, test_list[i:i+2])) for i in range(0, len(test_list), 2)]

print(res)
