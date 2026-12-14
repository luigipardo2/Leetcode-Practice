# 13. Roman to Integer

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/roman-to-integer/

**Topics:** Hash Table, Math, String

## Problem

Given a Roman numeral string `s`, convert it to an integer. Symbols are usually
written largest to smallest and added together, but when a smaller symbol comes
directly before a larger one, it is subtracted instead (e.g. `IV` = 4, `IX` = 9).

**Example:** `"MCMXCIV"` → `1994`

## My Approach (Version 1, O(n))

My approach uses a dictionary to find each symbols value, then decide whether to
add or subrtact it by comparing it to the next symbol. My code loops through
the string by index and checks if theres a symbol after the current one. If 
that next symbol is greater than the current one, I subtract them. If not, 
I add the symbol to the total.

## Complexity

- **Time:** O(n)
- **Space:** O(1)