from typing import List
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbers = sorted(Counter(nums).items(), key=lambda pair: pair[1], reverse = True)
        return [p[0] for p in numbers[:k]]



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2))  # expect [1, 2]
    print(sol.topKFrequent([1], 1))                 # expect [1]
    print(sol.topKFrequent([4, 4, 5, 5, 5, 6], 1))  # expect [5]