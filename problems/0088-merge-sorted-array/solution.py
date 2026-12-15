from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """Modify nums1 in place. Don't return anything."""
        i = m - 1
        j = n - 1
        k = m + n - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1

                


# Quick local test
if __name__ == "__main__":
    sol = Solution()

    a = [1, 2, 3, 0, 0, 0]
    sol.merge(a, 3, [2, 5, 6], 3)
    print(a)   # expect [1, 2, 2, 3, 5, 6]

    b = [1]
    sol.merge(b, 1, [], 0)
    print(b)   # expect [1]

    c = [0]
    sol.merge(c, 0, [1], 1)
    print(c)   # expect [1]

    d = [4, 5, 6, 0, 0, 0]
    sol.merge(d, 3, [1, 2, 3], 3)
    print(d)   # expect [1, 2, 3, 4, 5, 6]

    e = [0, 0, 3, 0, 0, 0]
    sol.merge(e, 3, [1, 2, 4], 3)
    print(e)   # expect [0, 0, 1, 2, 3, 4]