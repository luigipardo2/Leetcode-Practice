# 1. Two Sum

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/two-sum/

**Topics:** Array, Hash Table

## Problem

Given an array of integers `nums` and an integer `target`, return the indices
of the two numbers that add up to `target`. There is exactly one solution, and
the same element can't be used twice.

**Example:** `nums = [2, 7, 11, 15]`, `target = 9` → `[0, 1]` (because 2 + 7 = 9)

## My Approach (Version 1, O(n^2))

For each number in the list, I calculated what number adds to it to get the target.
I then checked if it shows up anywhere in the list after the current index. This is 
mainly due to duplicates like 3 + 3 = 6.

## (Version 2, O(n))

Only loops through the list once and uses a dictionary to remember every number seen
with its index. 

## Complexity

- **Time:** O(n)
- **Space:** O(n)
