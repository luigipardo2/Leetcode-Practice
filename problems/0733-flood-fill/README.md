# 733. Flood Fill

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/flood-fill/

**Topics:** Array, Depth-First Search, Breadth-First Search, Matrix

## Problem

Given an `m x n` integer grid `image`, a starting pixel `(sr, sc)`, and a new `color`, recolor the starting pixel and every pixel 4-directionally connected to it that shares the starting pixel's original color. Return the modified image.

## My Approach (Version 1, O(m * n))

My code uses depth first search, also known as DFS, with recursion to spread from the
starting pixel to every connected pixel of the same color. First the original color
is saved, then it is compared to the new color. If the original is already the new
color, nothing happens. Then my code goes to define dfs(r, c), and stops if (r, c)
is out of bounds or if it isnt the original color. Then the cell is painted and dfs
is called on its 4 neighbors.

## Complexity

- **Time:** O(m * n)
- **Space:** O(m * n)