# 200. Number of Islands

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/number-of-islands/

**Topics:** Array, Depth-First Search, Breadth-First Search, Union Find, Matrix

## Problem

Given an `m x n` grid of `"1"`s (land) and `"0"`s (water), return the number of
islands. An island is a group of land cells connected horizontally or vertically,
surrounded by water. The edges of the grid count as water.

**Example:** a grid with three separate groups of `"1"`s → `3`

## My Approach (Version 1, O(m * n))

My approach loops through every cell. Every time I find land that has not been
marked, I count it as a new island. DFS is then called to mark every connected
1 to the island so it isn't counted again. I keep a set of marked cells, dfs
stops if the cell is out of bounds, isnt land (1), or if its already marked.
Otherwise, dfs will check the neighbors.

Key concept: I used set (marked) to keep track of visited data instead of changing
them to 0 in order to show a solution where the input is intact.

## (Version 2, O(m * n))

Same idea, but the DFS uses my own stack instead of recursion due to pythons stack
being limited. A large island could crash version 1 with a RecursionError. Managing
my own stack avoids the limit.

## Complexity

- **Time:** O(m * n)
- **Space:** O(m * n)