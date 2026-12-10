from typing import List
import copy


class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original = image[sr][sc] 
        if original == color:
            return image
        
        def dfs(r, c):
            if r < 0 or r >= len(image) or c < 0 or c >= len(image[0]):
                return
            if image[r][c] != original:
                return
            image[r][c] = color 

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        dfs(sr, sc)
        return image


            

# ---------- Local tests ----------
if __name__ == "__main__":
    s = Solution()

    tests = [
        # (image, sr, sc, color, expected)
        ([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2,
         [[2, 2, 2], [2, 2, 0], [2, 0, 1]]),                 # Example 1
        ([[0, 0, 0], [0, 0, 0]], 0, 0, 0,
         [[0, 0, 0], [0, 0, 0]]),                            # Example 2: new color == old color
        ([[5]], 0, 0, 9,
         [[9]]),                                             # single cell
        ([[1, 2], [2, 1]], 0, 0, 3,
         [[3, 2], [2, 1]]),                                  # diagonal-only neighbor should NOT change
        ([[0, 0, 0], [0, 1, 1]], 1, 1, 1,
         [[0, 0, 0], [0, 1, 1]]),                            # start cell already the new color
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 2, 2, 7,
         [[7, 7, 7], [7, 7, 7], [7, 7, 7]]),                 # whole grid fills from a corner
    ]

    for i, (image, sr, sc, color, expected) in enumerate(tests, 1):
        result = s.floodFill(copy.deepcopy(image), sr, sc, color)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {status} | got {result}, expected {expected}")