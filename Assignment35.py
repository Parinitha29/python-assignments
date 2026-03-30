def is_perfect(n):
    divisors = [i for i in range(1, n + 1) if n % i == 0]
    return sum(divisors) // 2 == n

print(is_perfect(6))   # True
print(is_perfect(28))  # True