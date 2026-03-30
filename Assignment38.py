from collections import defaultdict

def histogram(lst):
    bins = defaultdict(int)
    for num in lst:
        start = (num // 10) * 10 + 1
        end = start + 9
        key = f"{start}-{end}"
        bins[key] += 1
    print(dict(bins))

histogram([13, 42, 15, 37, 22, 39, 41, 50])