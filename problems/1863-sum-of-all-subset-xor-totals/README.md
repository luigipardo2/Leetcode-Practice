# 1863. Sum of All Subset XOR Totals

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/sum-of-all-subset-xor-totals/

**Topics:** Array, Math, Backtracking, Bit Manipulation, Combinatorics, Enumeration

## Problem

Given an array `nums`, return the sum of the XOR totals of every subset of
`nums`. The XOR total of a subset is all its elements XORed together, and the
empty subset has an XOR total of `0`.

**Example:** `[1, 3]` → `6` (subsets `[]`, `[1]`, `[3]`, `[1,3]` give `0 + 1 + 3 + 2`)

## My Approach (Version 1, O(2^n))

In my approach, every subset is formed by deciding whether to include each number or
skip it. A recursive helper includes both choices for every number and adds up
the XOR total of every subset it finds.

## Complexity

- **Time:** O(2^n)
- **Space:** O(n)