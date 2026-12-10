from typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        largest_island = 0
        marked = set()

        def dfs(start_r, start_c):
            stack = [(start_r, start_c)]
            count = 0

            while stack:
                r, c = stack.pop()

                if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
                    continue
                if grid[r][c] != 1:
                    continue
                if (r, c) in marked:
                    continue

                marked.add((r, c))
                count += 1

                stack.append((r + 1, c))
                stack.append((r - 1, c))
                stack.append((r, c + 1))
                stack.append((r, c - 1))

            return count

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r, c) not in marked:
                    area = dfs(r, c)
                    if largest_island < area:
                        largest_island = area

        return largest_island






# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxAreaOfIsland([[0, 0, 1, 0], [1, 1, 1, 0], [0, 0, 0, 1]]))  # expect 4
    print(sol.maxAreaOfIsland([[0, 0, 0]]))                                # expect 0
    print(sol.maxAreaOfIsland([[1, 1], [1, 1]]))                           # expect 4
    print(sol.maxAreaOfIsland([[1, 0, 1], [0, 1, 0]]))                     # expect 1