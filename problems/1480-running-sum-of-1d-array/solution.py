from typing import List

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        result = []
        for i in range(len(nums)):
            if i == 0:
                result.append(nums[i])
            else:
                result.append(result[i - 1] + nums[i])
        return result




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.runningSum([1, 2, 3, 4]))       # expect [1, 3, 6, 10]
    print(sol.runningSum([1, 1, 1, 1, 1]))    # expect [1, 2, 3, 4, 5]
    print(sol.runningSum([3, 1, 2, 10, 1]))   # expect [3, 4, 6, 16, 17]