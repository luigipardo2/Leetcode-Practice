from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                box = (r // 3) * 3 + (c // 3)
                if cell in rows[r] or cell in cols[c] or cell in boxes[box]:
                    return False
                rows[r].add(cell)
                cols[c].add(cell)
                boxes[box].add(cell)
        return True
         
        
        
        
            




# Quick local test
if __name__ == "__main__":
    valid = [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"],
    ]
    # Same board, but the top-left cell is now "8" (repeats the 8 in column 0)
    invalid = [row[:] for row in valid]
    invalid[0][0] = "8"

    sol = Solution()
    print(sol.isValidSudoku(valid))    # expect True
    print(sol.isValidSudoku(invalid))  # expect False