from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        result = [[1]]
        for i in range(1, numRows):
            prev = result[-1]
            row = [1]
            for j in range(1, len(prev)):
                row.append(prev[j] + prev[j - 1])
            row.append(1)
            result.append(row)
        return result




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.generate(5))  # expect [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    print(sol.generate(1))  # expect [[1]]
    print(sol.generate(2))  # expect [[1], [1, 1]]