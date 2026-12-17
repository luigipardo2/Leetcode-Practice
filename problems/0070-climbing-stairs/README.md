# 70. Climbing Stairs

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/climbing-stairs/

**Topics:** Math, Dynamic Programming, Memoization

## Problem

You are climbing a staircase with `n` steps. Each time you can climb either 1 or
2 steps. Return the number of distinct ways to reach the top.

**Example:** `n = 3` → `3` (`1+1+1`, `1+2`, `2+1`)

## My Approach (Version 1, O(2^n))

My approach uses recursion with a base case of if n <= 2, it returns n. this ensures im
adding 2 and 1 for each increment of n.

## Complexity

- **Time:** O(2^n)
- **Space:** O(n)