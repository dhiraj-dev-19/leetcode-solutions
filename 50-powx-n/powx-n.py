class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        exp = abs(n)
        result = 1.0
        base = x

        while exp > 0:
            if exp & 1:
                result *= base
            base *= base
            exp >>= 1

        return 1.0 / result if n < 0 else result