class SumCalculator:
    def __init__(self, n):
        self.n = n

    def calculate_sum(self):
        return sum(range(1, self.n + 1))

n = int(input())
calc = SumCalculator(n)
print("Yigindi:", calc.calculate_sum())