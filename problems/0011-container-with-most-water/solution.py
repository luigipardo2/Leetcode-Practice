from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        area = 0
        

        while left < right:
            if min(height[left], height[right]) * (right - left) > area:
                area = min(height[left], height[right]) * (right - left)
            if height[left] > height[right]:
                right -= 1
            else:
                left += 1
        return area
                



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # expect 49
    print(sol.maxArea([1, 1]))                       # expect 1
    print(sol.maxArea([4, 3, 2, 1, 4]))              # expect 16