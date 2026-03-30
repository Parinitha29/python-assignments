# Example 1
lst1 = [15, 9, 10, 56, 23, 78, 5, 4, 9]
lst2 = [9, 4, 5, 36, 47, 26, 10, 45, 87]

# Use set for faster lookup and list comprehension
intersection = [x for x in lst1 if x in lst2]

print("Output:", intersection)

# Example 2
lst1 = [4, 9, 1, 17, 11, 26, 28, 54, 69]
lst2 = [9, 9, 74, 21, 45, 11, 63, 28, 26]

intersection = [x for x in lst1 if x in lst2]

print("Output:", intersection)
