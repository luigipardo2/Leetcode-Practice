# 217. Contains Duplicate

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/contains-duplicate/

**Topics:** Array, Hash Table, Sorting

## Problem

Given an array of integers `nums`, return `true` if any value appears at least
twice, and `false` if every element is distinct.

**Example:** `nums = [1, 2, 3, 1]` → `true` (because 1 appears twice)

## My Approach (Version 1, O(n))

Loop through the list once while using a set to remember every number seen. A set
is enough since I only need to know if a number is seen already and not where. A
set cannot contain duplicates anyways.


## Complexity

- **Time:** O(n)
- **Space:** O(n)