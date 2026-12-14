class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        length = 0
        n = len(s)
        for i in range(n - 1, -1, -1):
            if s[i] != " ":
                length += 1
            elif length != 0 and s[i] == " ":
                return length
        return length

# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.lengthOfLastWord("Hello World"))                  # expect 5
    print(sol.lengthOfLastWord("   fly me   to   the moon  "))  # expect 4
    print(sol.lengthOfLastWord("luffy is still joyboy"))        # expect 6
    print(sol.lengthOfLastWord("a"))                            # expect 1