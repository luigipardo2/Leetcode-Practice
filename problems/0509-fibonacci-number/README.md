# 509. Fibonacci Number

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/fibonacci-number/

**Topics:** Math, Dynamic Programming, Recursion, Memoization

## Problem

The Fibonacci sequence starts with `F(0) = 0` and `F(1) = 1`, and each later
number is the sum of the two before it: `F(n) = F(n - 1) + F(n - 2)`. Given `n`,
return `F(n)`.

**Example:** `n = 4` → `3`

## My Approach (Version 1, O(2^n))

My approach uses recursion that matches the definition with a base case of n<=1
returning n.

## (Version 2, O(n))

My approach builds the answer from the bottom up instead of recalculating, storing
each fibonacci number in a dictionary as they are calculated. When my code reaches
the fibonacci number for n, it returns it.

## Complexity

- **Time:** O(n)
- **Space:** O(n)