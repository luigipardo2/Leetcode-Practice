class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0
        if n < 0:
            return 1 / self.myPow(x, -n)
        return x * self.myPow(x, n - 1)
        


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(round(sol.myPow(2.0, 10), 5))   # expect 1024.0
    print(round(sol.myPow(2.1, 3), 5))    # expect 9.261
    print(round(sol.myPow(2.0, -2), 5))   # expect 0.25
    print(round(sol.myPow(5.0, 0), 5))    # expect 1.0