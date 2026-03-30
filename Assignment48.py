class Computation:
    def Factorial(self, n):
        result = 1
        for i in range(2, n+1):
            result *= i
        return result

    def naturalSum(self, n):
        return n * (n + 1) // 2

    def testPrime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    def testPrims(self, a, b):
        from math import gcd
        return gcd(a, b) == 1

    def tableMult(self, n):
        for i in range(1, 11):
            print(f"{n} x {i} = {n * i}")

    def allTablesMult(self):
        for i in range(1, 10):
            self.tableMult(i)
            print()

    @staticmethod
    def listDiv(n):
        return [i for i in range(1, n+1) if n % i == 0]

    @staticmethod
    def listDivPrim(n):
        return [i for i in Computation.listDiv(n) if Computation().testPrime(i)]

# Example usage
calc = Computation()
print("Factorial of 5:", calc.Factorial(5))
print("Sum of first 5 numbers:", calc.naturalSum(5))
print("Is 7 prime?:", calc.testPrime(7))
print("Are 4 and 9 co-prime?:", calc.testPrims(4, 9))
print("Divisors of 28:", Computation.listDiv(28))
print("Prime divisors of 28:", Computation.listDivPrim(28))