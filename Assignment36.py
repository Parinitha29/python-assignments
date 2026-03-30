from functools import reduce

def concat_dicts(*dicts):
    return reduce(lambda a, b: {**a, **b}, dicts)

print(concat_dicts({1:10, 2:20}, {3:30, 4:40}, {5:50, 6:60}))