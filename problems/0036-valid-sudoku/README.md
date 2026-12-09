# 36. Valid Sudoku

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/valid-sudoku/

**Topics:** Array, Hash Table, Matrix

## Problem

Given a 9×9 Sudoku board, determine whether the filled cells are valid: each row,
each column, and each of the nine 3×3 sub-boxes must contain the digits 1–9 with
no repeats. Empty cells are `"."`. The board doesn't need to be solvable.

**Example:** a board with two `"8"`s in the same column → `false`

## My Approach (Version 1, O(1))

For my approach, my code checks all 3 sudoku rules one after the other, with a 
blank set for each row, column, and box to see if there are any repeated numbers
within them. Empty cells are ignored. The actual code starts with iterating
through each row, then each cell in each row. If there are any repeats, my code
returns false. I then repeat the same process for every column and every box. For
the boxes, I used 2 loops to pick the box, essentialy 0-2 for the x axis and 0-2
for the y, and then went through its cells with range(br * 3, br * 3 + 3) and
range(bc * 3, bc * 3 + 3). If no repeats are found, my code returns True.

## (Version 2, O(1))

For my approach, all 3 rules are checked at the same time, visiting each cell
only once. My code keeps 9 sets each for rows, columns, and boxes. For each cell,
my code finds its box. If the digit is in any set already, returns False. Lastly, 
the digit is added to all 3 sets.

## Complexity

Complexity is due to the board always being 9 x 9 in a sudoku.

- **Time:** O(1)
- **Space:** O(1)