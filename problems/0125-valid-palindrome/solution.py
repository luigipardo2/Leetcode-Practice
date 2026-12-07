class Solution:
    def isPalindrome(self, s: str) -> bool:
        checker = []
        for c in s:
            if c.isalnum():
                checker.append(c.lower())
        return checker == checker[::-1]
            



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isPalindrome("A man, a plan, a canal: Panama"))  # expect True
    print(sol.isPalindrome("race a car"))                      # expect False
    print(sol.isPalindrome(" "))                               # expect True