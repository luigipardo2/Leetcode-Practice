# 1137. N-th Tribonacci Number

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/n-th-tribonacci-number/

**Topics:** Math, Dynamic Programming, Memoization

## Problem

The Tribonacci sequence is defined as `T(0) = 0`, `T(1) = 1`, `T(2) = 1`, and
`T(n) = T(n - 1) + T(n - 2) + T(n - 3)`. Given `n`, return `T(n)`.

**Example:** `n = 4` → `4`

## My Approach (Version 1, O(3^n))

My approach uses recursion with base cases of n == 2, return 2 and n <= 1 returns n.
My code then uses a recursive call returning tribonacci of n - 1 plus tribonacci of 
n - 2 plus tribonacci of n - 3.

## Complexity

- **Time:** O(3^n)
- **Space:** O(n)