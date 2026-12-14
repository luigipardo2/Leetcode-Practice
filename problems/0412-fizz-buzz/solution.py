from typing import List

class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        result = []
        for num in range(1, n + 1):
            if num % 3 == 0 and num % 5 == 0:
                result.append("FizzBuzz")
            elif num % 3 == 0:
                result.append("Fizz")
            elif num % 5 == 0:
                result.append("Buzz")
            else:
                result.append(str(num))
        return result



# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.fizzBuzz(3))   # expect ['1', '2', 'Fizz']
    print(sol.fizzBuzz(5))   # expect ['1', '2', 'Fizz', '4', 'Buzz']
    print(sol.fizzBuzz(15))  # expect [..., '14', 'FizzBuzz']