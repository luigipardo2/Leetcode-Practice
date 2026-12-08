from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        cheapest = prices[0]
        for price in prices:
            if price - cheapest > profit:
                profit = price - cheapest
            if cheapest > price:
                cheapest = price
        return profit

            
                
        
            



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProfit([7, 1, 5, 3, 6, 4]))  # expect 5
    print(sol.maxProfit([7, 6, 4, 3, 1]))     # expect 0
    print(sol.maxProfit([2, 4, 1]))           # expect 2