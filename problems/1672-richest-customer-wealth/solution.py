from typing import List

class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        richest_wealth = 0
        for i in range(len(accounts)):
            wealth = 0
            for j in range(len(accounts[i])):
                wealth += accounts[i][j]
            if wealth > richest_wealth:
                richest_wealth = wealth
        return richest_wealth


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.maximumWealth([[1, 2, 3], [3, 2, 1]]))              # expect 6
    print(sol.maximumWealth([[1, 5], [7, 3], [3, 5]]))            # expect 10
    print(sol.maximumWealth([[2, 8, 7], [7, 1, 3], [1, 9, 5]]))   # expect 17