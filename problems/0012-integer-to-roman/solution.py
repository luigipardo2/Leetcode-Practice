class Solution:
    def intToRoman(self, num: int) -> str:
        roman = {"M": 1000, "CM": 900, "D": 500, "CD": 400, "C": 100, "XC": 90,
         "L": 50, "XL": 40, "X": 10, "IX": 9, "V": 5, "IV": 4, "I": 1}
        
        result = ""

        while num > 0:
            for symbol, value in roman.items():
                while num - value >= 0:
                    result += symbol
                    num -= value
        return result

# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.intToRoman(3))     # expect III
    print(sol.intToRoman(4))     # expect IV
    print(sol.intToRoman(58))    # expect LVIII
    print(sol.intToRoman(1994))  # expect MCMXCIV
    print(sol.intToRoman(3749))  # expect MMMDCCXLIX