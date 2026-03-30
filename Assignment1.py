list1 = ["M", "na", "i", "Kh"]
list2 = ["y", "me", "s", "an"]

#combine index-wise
result = [[a, b] for a, b in
zip (list1, list2)]

print(result)