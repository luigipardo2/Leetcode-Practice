from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        anagrams = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in anagrams:
                anagrams[key].append(word)
            else:
                new_list = []
                new_list.append(word)
                anagrams[key] = new_list
        for value in anagrams.values():
            result.append(value)
        return result
            




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # expect groups: [eat, tea, ate], [tan, nat], [bat] (any order)
    print(sol.groupAnagrams([""]))   # expect [[""]]
    print(sol.groupAnagrams(["a"]))  # expect [["a"]]