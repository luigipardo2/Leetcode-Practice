# 167. Two Sum II – Input Array Is Sorted

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

**Topics:** Array, Two Pointers, Binary Search

## Problem

Given a 1-indexed array of integers `numbers` sorted in non-decreasing order,
find two numbers that add up to `target` and return their indices as
`[index1, index2]` (1-indexed). There is exactly one solution, the same element
can't be used twice, and the solution must use only constant extra space.

**Example:** `numbers = [2, 7, 11, 15]`, `target = 9` → `[1, 2]`

## My Approach (Version 1, O(n))

Due to the array being sorted, my code uses two pointers, one at each end, and
the sum of both numbers determines which pointer moves. If the sum is too big,
my right pointer moves left to a smaller number. If the sum is too small, my
left pointer moves right to a bigger number until the pointers add up to the
target.

## Complexity

- **Time:** O(n)
- **Space:** O(1)