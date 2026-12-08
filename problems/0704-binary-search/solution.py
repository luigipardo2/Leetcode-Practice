from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                return mid
        return -1




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.search([-1, 0, 3, 5, 9, 12], 9))   # expect 4
    print(sol.search([-1, 0, 3, 5, 9, 12], 2))   # expect -1
    print(sol.search([5], 5))                    # expect 0
    print(sol.search([2, 5], 2))                 # expect 0