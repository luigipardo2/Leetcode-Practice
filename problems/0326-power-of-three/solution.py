class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n < 1:
            return False
        if n == 1:
            return True
        if n % 3 != 0:
            return False
        return self.isPowerOfThree(n // 3)
        


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isPowerOfThree(27))  # expect True
    print(sol.isPowerOfThree(1))   # expect True
    print(sol.isPowerOfThree(9))   # expect True
    print(sol.isPowerOfThree(45))  # expect False
    print(sol.isPowerOfThree(0))   # expect False
    print(sol.isPowerOfThree(-3))  # expect False