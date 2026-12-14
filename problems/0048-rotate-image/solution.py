from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """Modify matrix in place. Don't return anything."""
        n = len(matrix)
        rotated = []

        for c in range(n):
            new_row = []
            for r in range(n - 1, -1, -1):
                new_row.append(matrix[r][c])
            rotated.append(new_row)
        matrix[:] = rotated




# Quick local test
if __name__ == "__main__":
    sol = Solution()

    m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    sol.rotate(m1)
    print(m1)   # expect [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    m2 = [[1, 2], [3, 4]]
    sol.rotate(m2)
    print(m2)   # expect [[3, 1], [4, 2]]

    m3 = [[1]]
    sol.rotate(m3)
    print(m3)   # expect [[1]]