# 704. Binary Search

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/binary-search/

**Topics:** Array, Binary Search

## Problem

Given a sorted (ascending) array of integers `nums` and an integer `target`,
return the index of `target` if it exists, or `-1` if it doesn't. The algorithm
must run in O(log n) time.

**Example:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 9` → `4`

## My Approach (Version 1, O(log n))

Due to the array being sorted, my code can check the middle element and throw away
the half the target can't be in. This way, the entire list does not need to be
checked. My code starts at both ends of the list, finds the middle and compares
it to target. If it is target, the index is returned. If not, the half without
target gets thrown away and the check is ran again with the middle of the half
thats left.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)