from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        
        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]
            elif total > target:
                right -= 1
            else:
                left += 1

        



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2, 7, 11, 15], 9))   # expect [1, 2]
    print(sol.twoSum([2, 3, 4], 6))        # expect [1, 3]
    print(sol.twoSum([-1, 0], -1))         # expect [1, 2]