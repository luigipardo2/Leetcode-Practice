# 1480. Running Sum of 1d Array

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/running-sum-of-1d-array/

**Topics:** Array, Prefix Sum

## Problem

Given an array `nums`, return an array where each element is the sum of all
elements of `nums` up to and including that index.

**Example:** `[1, 2, 3, 4]` → `[1, 3, 6, 10]`

## My Approach (Version 1, O(n^2))

My code adds, for each position, every number in the list nums up to that number.
I start with an empty result and append a 0 at the given index. Then, my code 
iterates through nums up until the index and adds them. It is then added to that
zero. After going through all of nums, the result is returned.

## (Version 2, O(n))

This version adds the previous sum to the new number introduced by the index and
appends it to the result. The Time complexity is O(n) due to only one for loop
being used instead of 2 like in version 1. Index 0 is handled as a special
case.

## Complexity

- **Time:** O(n)
- **Space:** O(n)