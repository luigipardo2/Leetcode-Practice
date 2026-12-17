# 258. Add Digits

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/add-digits/

**Topics:** Math, Simulation, Number Theory

## Problem

Given an integer `num`, repeatedly add all its digits until the result has only
one digit, and return it.

**Example:** `38` → `3 + 8 = 11` → `1 + 1 = 2` → `2`

## My Approach (Version 1, O(log n))

My approach involves the base case, if num is <= 9, the sum of its digits is num.
I then add the digits onto a variable and recursively call the function on that
variable.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)