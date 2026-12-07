from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            number = target - num
            if number in seen:
                return [seen[number], i]
            else:
                seen[num] = i

# Quick local test
if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))  # expect [0, 1]
    print(s.twoSum([3, 2, 4], 6))       # expect [1, 2]
    print(s.twoSum([3, 3], 6))          # expect [0, 1]