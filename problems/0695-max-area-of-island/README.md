# 695. Max Area of Island

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/max-area-of-island/

**Topics:** Array, Depth-First Search, Breadth-First Search, Union Find, Matrix

## Problem

Given an `m x n` binary grid where `1` is land and `0` is water, return the area
(number of cells) of the largest island. An island is a group of `1`s connected
horizontally or vertically. Return `0` if there is no island.

**Example:** `[[0,0,1,0],[1,1,1,0],[0,0,0,1]]` → `4`

## My Approach (Version 1, O(m * n))

Loop through every cell in the grid. Every time my code finds a land cell that
has not been visited, I find the rest of the island with iterative DFS, count
how many cells it has, and keep track of the largest count (largest island).

## Complexity

- **Time:** O(m * n)
- **Space:** O(m * n)