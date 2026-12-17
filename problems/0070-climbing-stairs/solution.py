class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)
        


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.climbStairs(1))   # expect 1
    print(sol.climbStairs(2))   # expect 2
    print(sol.climbStairs(3))   # expect 3
    print(sol.climbStairs(4))   # expect 5
    print(sol.climbStairs(10))  # expect 89