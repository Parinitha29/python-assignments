# Take input
str_input = input("Enter a string: ")

# Use set to count unique characters
if len(set(str_input)) == 2:
    print("Yes")
else:
    print("No")
