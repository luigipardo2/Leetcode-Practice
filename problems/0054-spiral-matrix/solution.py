from typing import List

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        spiral = []
        left = 0
        right = len(matrix[0]) - 1
        top = 0
        bottom = len(matrix) - 1

        while top <= bottom and left <= right:
            for c in range(left, right + 1):
                spiral.append(matrix[top][c])
            top += 1

            for r in range(top, bottom + 1):
                spiral.append(matrix[r][right])
            right -= 1

            if top <= bottom:
                for c in range(right, left -1, -1):
                    spiral.append(matrix[bottom][c])
                bottom -= 1

            if left <= right:
                for r in range(bottom, top - 1, -1):
                    spiral.append(matrix[r][left])
                left += 1
                
        return spiral


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    # expect [1, 2, 3, 6, 9, 8, 7, 4, 5]
    print(sol.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
    # expect [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    print(sol.spiralOrder([[1]]))
    # expect [1]
    print(sol.spiralOrder([[1, 2, 3]]))
    # expect [1, 2, 3]