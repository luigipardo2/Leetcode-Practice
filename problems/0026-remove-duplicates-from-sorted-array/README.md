# 26. Remove Duplicates from Sorted Array

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/

**Topics:** Array, Two Pointers

## Problem

Given an integer array `nums` sorted in non-decreasing order, remove the
duplicates in place so each unique element appears once, keeping their relative
order. Return `k`, the number of unique elements. Only the first `k` elements of
`nums` are checked.

**Example:** `[0,0,1,1,1,2,2,3,3,4]` → `k = 5`, first 5 elements `[0,1,2,3,4]`

## My Approach (Version 1, O(n))

My code uses a write pointer and a seen set to remove duplicates and move all
unique numbers to the start of the array. The write pointer also keeps track 
of the number of unique numbers.

## Complexity

- **Time:** O(n)
- **Space:** O(n)