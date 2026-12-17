class Solution:
    def addDigits(self, num: int) -> int:
        temp = 0

        if num <= 9:
            return num
        while num > 0:
            temp += num % 10
            num //= 10
        return self.addDigits(temp)


# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.addDigits(38))   # expect 2
    print(sol.addDigits(199))  # expect 1
    print(sol.addDigits(9))    # expect 9
    print(sol.addDigits(0))    # expect 0