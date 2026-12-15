from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()
        k = 0
        for i in range(len(nums)):
            if nums[i] not in seen:
                seen.add(nums[i])
                nums[k] = nums[i]
                k += 1
        return k

        



# Quick local test
if __name__ == "__main__":
    sol = Solution()

    a = [1, 1, 2]
    k = sol.removeDuplicates(a)
    print(k, a[:k])   # expect 2 [1, 2]

    b = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = sol.removeDuplicates(b)
    print(k, b[:k])   # expect 5 [0, 1, 2, 3, 4]

    c = [7]
    k = sol.removeDuplicates(c)
    print(k, c[:k])   # expect 1 [7]