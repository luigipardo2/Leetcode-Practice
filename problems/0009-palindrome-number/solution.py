class Solution:
    def isPalindrome(self, x: int) -> bool:
        num_reverse = []

        if x < 0:
            return False

        while x != 0:
            num_reverse.append(x % 10)
            x //= 10

        left = 0
        right = len(num_reverse) - 1

        while left < right:
            if num_reverse[left] == num_reverse[right]:
                left += 1
                right -= 1
            else:
                return False
        return True

        

        



        
        
            


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isPalindrome(121))    # expect True
    print(sol.isPalindrome(-121))   # expect False
    print(sol.isPalindrome(10))     # expect False
    print(sol.isPalindrome(0))      # expect True
    print(sol.isPalindrome(12321))  # expect True