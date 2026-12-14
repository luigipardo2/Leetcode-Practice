from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """Modify nums in place. Don't return anything."""
        to_pop = []
        count = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                to_pop.append(i)
        for idx in to_pop:
            nums.pop(idx - count)
            nums.append(0)
            count += 1

            



# Quick local test
if __name__ == "__main__":
    sol = Solution()

    a = [0, 1, 0, 3, 12]
    sol.moveZeroes(a)
    print(a)   # expect [1, 3, 12, 0, 0]

    b = [0]
    sol.moveZeroes(b)
    print(b)   # expect [0]

    c = [1, 2, 3]
    sol.moveZeroes(c)
    print(c)   # expect [1, 2, 3]

    d = [0, 0, 1]
    sol.moveZeroes(d)
    print(d)   # expect [1, 0, 0]