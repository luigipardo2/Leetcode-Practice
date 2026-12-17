# 326. Power of Three

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/power-of-three/

**Topics:** Math, Recursion

## Problem

Given an integer `n`, return `true` if it is a power of three (`n == 3ˣ` for
some integer `x ≥ 0`), and `false` otherwise.

**Example:** `27` → `true`, `45` → `false`

## My Approach (Version 1, O(log n))

My approach is to first check if n is less than 1. If it is, return False. Then
I check if n is 1, if it is return True. Lastly, I check that 3 is a factor of n
and recursively call the function with n // 3.

## Complexity

- **Time:** O(log n)
- **Space:** O(log n)