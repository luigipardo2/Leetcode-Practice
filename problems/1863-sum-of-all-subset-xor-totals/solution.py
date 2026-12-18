from typing import List

class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:

        def helper(i, total):
            if i == len(nums):
                return total
            include = helper(i + 1, total ^ nums[i])
            skip = helper(i + 1, total)
            return include + skip

        return helper(0, 0)
        



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.subsetXORSum([1, 3]))              # expect 6
    print(sol.subsetXORSum([5, 1, 6]))           # expect 28
    print(sol.subsetXORSum([3, 4, 5, 6, 7, 8]))  # expect 480