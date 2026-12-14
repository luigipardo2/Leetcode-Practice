class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        result = 0
        for i in range(len(s)):
            value = roman[s[i]]
            if i + 1 in range(len(s)) and value < roman[s[i + 1]]:
                result -= value
            else:
                result += value
        return result
            

                




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.romanToInt("III"))      # expect 3
    print(sol.romanToInt("IV"))       # expect 4
    print(sol.romanToInt("LVIII"))    # expect 58
    print(sol.romanToInt("MCMXCIV"))  # expect 1994