# 238. Product of Array Except Self

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/product-of-array-except-self/

**Topics:** Array, Prefix Sum

## Problem

Given an integer array `nums`, return an array `answer` where `answer[i]` is the
product of all elements of `nums` except `nums[i]`. It must run in O(n) time
without using division.

**Example:** `nums = [1, 2, 3, 4]` → `[24, 12, 8, 6]`

## My Approach (Version 1, O(n^2))

My initial approach loops through each index (i), starting at the first, and then loops
again via a nested loop through each index(j) and muliplies all numbers as long as
j != i, appending the result to result. The loops ensure that answer[i] is the product
of all elements except num[i]. This approach is too slow for leetcode.

## (Version 2, O(n))

Each answer is (product of everything to its left) * (product of everything to its right).
The code builds both on separate loops instead of one nested loop for better time complexity.

## Complexity

- **Time:** O(n)
- **Space:** O(n)