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

## (Version 2, O(1) space)

My approach builds the reversed number directly using math instead of creating
a list. First, if x is negative, return False. Then, save the original value 
since it will change to 0 as we peel off digits. While x is not 0, peel off
the digit and attach it to num_reverse. Then we return True if the reverse is
equal to the original, false if not.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)