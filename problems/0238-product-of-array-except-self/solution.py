from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        left = [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]

        right = [1] * n
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        answer = []
        for i in range(n):
            answer.append(left[i] * right[i])
        return answer
        

            



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.productExceptSelf([1, 2, 3, 4]))        # expect [24, 12, 8, 6]
    print(sol.productExceptSelf([-1, 1, 0, -3, 3]))   # expect [0, 0, 9, 0, 0]
    print(sol.productExceptSelf([2, 3]))              # expect [3, 2]