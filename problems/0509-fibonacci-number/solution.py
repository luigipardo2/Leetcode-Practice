class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        return self.fib(n - 1) + self.fib(n - 2)
            

            

                



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.fib(0))   # expect 0
    print(sol.fib(1))   # expect 1
    print(sol.fib(2))   # expect 1
    print(sol.fib(4))   # expect 3
    print(sol.fib(10))  # expect 55