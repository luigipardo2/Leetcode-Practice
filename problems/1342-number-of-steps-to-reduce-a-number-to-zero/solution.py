class Solution:
    def numberOfSteps(self, num: int) -> int:

        if num <= 0:
            return num
        if num % 2 == 0:
            return self.numberOfSteps(num // 2) + 1
        else:
            return self.numberOfSteps(num - 1) + 1
        
        


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.numberOfSteps(14))   # expect 6
    print(sol.numberOfSteps(8))    # expect 4
    print(sol.numberOfSteps(123))  # expect 12
    print(sol.numberOfSteps(0))    # expect 0