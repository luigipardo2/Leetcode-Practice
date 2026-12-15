class Solution:
    def isPowerOfTwo(self, n: int) -> bool:

        while True:
            if n < 1:
                return False
            if n == 1:
                return True
            if n % 2 == 1:
                return False
            n //= 2


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isPowerOfTwo(1))    # expect True
    print(sol.isPowerOfTwo(16))   # expect True
    print(sol.isPowerOfTwo(3))    # expect False
    print(sol.isPowerOfTwo(6))    # expect False
    print(sol.isPowerOfTwo(0))    # expect False
    print(sol.isPowerOfTwo(-8))   # expect False