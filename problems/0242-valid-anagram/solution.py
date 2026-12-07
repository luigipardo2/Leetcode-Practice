class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        string1 = {}
        string2 = {}
        for c in s:
            if c in string1:
                string1[c] += 1
            else:
                string1[c] = 1
        for c in t:
            if c in string2:
                string2[c] += 1
            else:
                string2[c] = 1
        return string1 == string2
        
        



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isAnagram("anagram", "nagaram"))  # expect True
    print(sol.isAnagram("rat", "car"))          # expect False
    print(sol.isAnagram("a", "ab"))             # expect False