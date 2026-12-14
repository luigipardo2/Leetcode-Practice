from typing import List

class Solution:
    def reverseString(self, s: List[str]) -> None:
        """Modify s in place. Don't return anything."""
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
        


# Quick local test
if __name__ == "__main__":
    sol = Solution()

    s1 = ["h", "e", "l", "l", "o"]
    sol.reverseString(s1)
    print(s1)   # expect ['o', 'l', 'l', 'e', 'h']

    s2 = ["H", "a", "n", "n", "a", "h"]
    sol.reverseString(s2)
    print(s2)   # expect ['h', 'a', 'n', 'n', 'a', 'H']

    s3 = ["a"]
    sol.reverseString(s3)
    print(s3)   # expect ['a']