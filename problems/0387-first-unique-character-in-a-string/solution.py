class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen = {}
        for i in range(len(s)):
            if s[i] not in seen:
                seen[s[i]] = 1
            else:
                seen[s[i]] += 1
        for char, count in seen.items():
            if count == 1:
                return s.index(char)
        return -1
                

        
        




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.firstUniqChar("leetcode"))      # expect 0
    print(sol.firstUniqChar("loveleetcode"))  # expect 2
    print(sol.firstUniqChar("aabb"))          # expect -1
    print(sol.firstUniqChar("z"))             # expect 0