# 344. Reverse String

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/reverse-string/

**Topics:** Two Pointers, String

## Problem

Given a string as an array of characters `s`, reverse it in place using O(1)
extra memory.

**Example:** `["h","e","l","l","o"]` → `["o","l","l","e","h"]`

## My Approach (Version 1, O(n))

My solution starts with 2 pointers at the first and last characters of the list
and swap them. The pointers then move towards each other and keep swapping until
they reach the middle or pass each other.

## Complexity

- **Time:** O(n)
- **Space:** O(1)