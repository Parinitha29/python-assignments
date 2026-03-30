from functools import reduce

lst_2d = [[1, 2], [3, 4], [5, 6]]
flattened = reduce(lambda x, y: x + y, lst_2d)
print(flattened)
