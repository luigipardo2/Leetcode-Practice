from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = set()
            for cell in row:
                if cell == ".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)

        for c in range(9):
            seen = set()
            for r in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                if cell in seen:
                    return False
                seen.add(cell)

        for br in range(3):
            for bc in range(3):
                seen = set()
                for r in range(br * 3, br * 3 + 3):
                    for c in range(bc * 3, bc * 3 + 3):
                        cell = board[r][c]
                        if cell == ".":
                            continue
                        if cell in seen:
                            return False
                        seen.add(cell)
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