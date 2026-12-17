class Solution:
    def tribonacci(self, n: int) -> int:

        if n == 2:
            return 1
        if n <= 1:
            return n
        return self.tribonacci(n - 1) + self.tribonacci(n - 2) + self.tribonacci(n - 3)


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.tribonacci(0))   # expect 0
    print(sol.tribonacci(2))   # expect 1
    print(sol.tribonacci(4))   # expect 4
    print(sol.tribonacci(7))   # expect 24