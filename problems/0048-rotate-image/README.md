# 48. Rotate Image

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/rotate-image/

**Topics:** Array, Math, Matrix

## Problem

Given an `n x n` 2D matrix, rotate it 90 degrees clockwise in place, without
allocating another matrix.

**Example:** `[[1,2,3],[4,5,6],[7,8,9]]` → `[[7,4,1],[8,5,2],[9,6,3]]`

## My Approach (Version 1, O(n^2))

My code rotates the 2D matrix 90 degrees clockwise. For each column, my code
walks through the rows from bottom to top and adds matrix[r][c] into a new
row. Each new row is appended to a separate matrix variable and then the
whole result is copied back into the original matrix with matrix[:] = rotated.

matrix[:] = rotated is necessary because it actually replaced the original 
list, matrix = rotated would just point to the new list and wouldn't actually
edit the contents of the original.

## (Version 2, O(n^2))

My aproach for version 2 is rotate the matrix without a second matrix, simply
with a transpose and then reversing each row. This ends up having a space
complexity of O(1) instead of O(n^2).

## Complexity

- **Time:** O(n^2)
- **Space:** O(1)