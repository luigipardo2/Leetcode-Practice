# 54. Spiral Matrix

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/spiral-matrix/

**Topics:** Array, Matrix, Simulation

## Problem

Given an `m x n` matrix, return all of its elements in spiral order, starting
at the top-left and moving clockwise inward.

**Example:** `[[1,2,3],[4,5,6],[7,8,9]]` → `[1,2,3,6,9,8,7,4,5]`

## My Approach (Version 1, O(m * n))

My approach for this problem was to keep track of four borders of the matrix
as they are visited. For example, once the entire top row is visited, the top
border moves one "down", although its +1, etc. The pattern is go right until 
the end, top +=1, go down until the end, right -= 1, if top <= bottom, go left
until the end, bottom -= 1, and then if left <= right, go up until the end, 
left += 1. Repeat while the top <= bottom and left <= right. 

## Complexity

- **Time:** O(m * n)
- **Space:** O(1)