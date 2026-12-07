# 125. Valid Palindrome

**Difficulty:** Easy
**Link:** https://leetcode.com/problems/valid-palindrome/
**Topics:** Two Pointers, String

## Problem

Given a string `s`, return `true` if it is a palindrome after converting all
uppercase letters to lowercase and removing all non-alphanumeric characters.

**Example:** `"A man, a plan, a canal: Panama"` → `true`

## My Approach (Version 1, O(?))

Makes sure string is only alphanumeric values, then checks if it matches its reverse.

## Complexity

- **Time:** O(n)
- **Space:** O(n)