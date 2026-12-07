from typing import List
from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            key = frozenset(Counter(word).items())
            if key in anagrams:
                anagrams[key].append(word)
            else:
                anagrams[key] = [word]
        return list(anagrams.values())
        return result
            




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # expect groups: [eat, tea, ate], [tan, nat], [bat] (any order)
    print(sol.groupAnagrams([""]))   # expect [[""]]
    print(sol.groupAnagrams(["a"]))  # expect [["a"]]