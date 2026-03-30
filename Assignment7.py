from functools import reduce

lst = ['1ac21', '23fg', '456', '098d', '1', 'kls']

def product_of_digits(s):
    digits = [int(c) for c in s if c.isdigit()]
    if not digits:
        return 1
    return reduce(lambda x, y: x * y, digits)

# sort based on product_of_digits
result = sorted(lst, key=product_of_digits)

print(result)
