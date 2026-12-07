# 242. Valid Anagram

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/valid-anagram/

**Topics:** Hash Table, String, Sorting

## Problem

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and
`false` otherwise. An anagram uses all the same letters the same number of
times, in any order.

**Example:** `s = "anagram"`, `t = "nagaram"` → `true`

## My Approach (Version 1, O(n))
Counts how many times each character is in each string, then compares the counts
and the characters.


## Complexity

- **Time:** O(n)
- **Space:** O(1)