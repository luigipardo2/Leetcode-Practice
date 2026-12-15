# 9. Palindrome Number

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/palindrome-number/

**Topics:** Math

## Problem

Given an integer `x`, return `true` if `x` reads the same forward and backward,
and `false` otherwise.

**Example:** `121` → `true`, `-121` → `false`

## My Approach (Version 1, O(log n))

My approach peels off digits one at a time into a list, then checks the whole
list with 2 pointers, one at the start and one at the end of the list. If the
ends of the list are the same number, the pointers make their way inwards and
keep checking. If the pointers cross and the numbers are all equal, returns 
True. If the number is negative or one of the checks were not equal, False
is returned.

## Complexity

- **Time:** O(log n)
- **Space:** O(log n)