class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        neg = x < 0
        x = abs(x)

        while x:
            res = res * 10
            res += x % 10
            x //= 10
        
        if (res > 2**31 - 1 or x < -2**31):
            res = 0

        return -res if neg else res