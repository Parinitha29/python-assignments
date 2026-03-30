list1 = [1, 2, 3, 4, 5, 6]
running_sum = []
total = 0  # Initialize total before using it

for num in list1:
    total += num
    running_sum.append(total)

print(running_sum)
