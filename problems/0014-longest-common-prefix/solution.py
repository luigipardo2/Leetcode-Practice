from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = strs[0]

        for word in strs[1:]:
            for i in range(len(result)):
                if i >= len(word) or word[i] != result[i]:
                    result = result[:i]
                    break
        return result

                    



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.longestCommonPrefix(["flower", "flow", "flight"]))  # expect "fl"
    print(sol.longestCommonPrefix(["dog", "racecar", "car"]))     # expect ""
    print(sol.longestCommonPrefix(["alone"]))                     # expect "alone"
    print(sol.longestCommonPrefix(["ab", "a"]))                   # expect "a"