# 231. Power of Two

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/power-of-two/

**Topics:** Math, Bit Manipulation, Recursion

## Problem

Given an integer `n`, return `true` if it is a power of two (`n == 2ˣ` for some
integer `x ≥ 0`), and `false` otherwise.

**Example:** `16` → `true`, `6` → `false`

## My Approach (Version 1, O(log n))

My aproach is to keep dividing n by 2. A power of 2 will eventually hit 1. Anything
that hits below returns False. If it reaches 1 or is 1, it will return True.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)