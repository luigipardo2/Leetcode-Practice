class Solution:
    def isPalindrome(self, x: int) -> bool:
        num_reverse = 0
        original = x

        if x < 0:
            return False

        while x != 0:
            num_reverse = num_reverse * 10 + (x % 10)
            x //= 10

        return num_reverse == original


        

        



        
        
            


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isPalindrome(121))    # expect True
    print(sol.isPalindrome(-121))   # expect False
    print(sol.isPalindrome(10))     # expect False
    print(sol.isPalindrome(0))      # expect True
    print(sol.isPalindrome(12321))  # expect True