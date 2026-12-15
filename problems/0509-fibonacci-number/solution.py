class Solution:
    def fib(self, n: int) -> int:
        fib_nums = {0: 0, 1: 1}

        for i in range(2, n + 1):
            fib_nums[i] = fib_nums[i - 1] + fib_nums[i - 2]

        return fib_nums[n]
            

            

                



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.fib(0))   # expect 0
    print(sol.fib(1))   # expect 1
    print(sol.fib(2))   # expect 1
    print(sol.fib(4))   # expect 3
    print(sol.fib(10))  # expect 55