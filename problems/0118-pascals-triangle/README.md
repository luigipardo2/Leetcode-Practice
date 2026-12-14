# 118. Pascal's Triangle

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/pascals-triangle/

**Topics:** Array, Dynamic Programming

## Problem

Given an integer `numRows`, return the first `numRows` rows of Pascal's triangle.
Each row starts and ends with `1`, and every inner number is the sum of the two
numbers directly above it.

**Example:** `numRows = 5` → `[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]`

## My Approach (Version 1, O(n^2))

My code builds the triangle one row at a time, using the row above to fill in new
rows. I start with result = [[1]], then for each new row, i take the previous row
and start it with 1, and for each inner position between the first and last position
of the previous row, i add the 2 numbers above it. I then end the row by adding 1 and
add the row to result.

## Complexity

- **Time:** O(n^2)
- **Space:** O(n^2)