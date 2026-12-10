from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island_count = 0
        marked = set()

        def dfs(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
                return
            if grid[r][c] != "1":
                return
            if (r, c) in marked:
                return
            
            marked.add((r, c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in marked:
                    dfs(r, c)
                    island_count += 1
        return island_count


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.numIslands([
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"],
    ]))  # expect 1
    print(sol.numIslands([
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"],
    ]))  # expect 3
    print(sol.numIslands([["0"]]))  # expect 0