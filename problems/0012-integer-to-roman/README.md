# 12. Integer to Roman

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/integer-to-roman/

**Topics:** Hash Table, Math, String

## Problem

Given an integer `num` between 1 and 3999, convert it to a Roman numeral.
Symbols are written from largest to smallest and added together, except for six
subtractive pairs where a smaller symbol comes before a larger one: `IV` (4),
`IX` (9), `XL` (40), `XC` (90), `CD` (400), and `CM` (900).

**Example:** `1994` → `"MCMXCIV"`

## My Approach (Version 1, O(1))

My solution always checks the biggest value it can take out of num first, then
adds its corresponding roman numeral to the string. The value is then subtracted 
from num. The loop keeps going until num equals zero, and the resulting string
is returned. Treating pairs like IV and IX as a single symbols in my dictionary
means I didn't need any special case handling.

## Complexity

- **Time:** O(1)
- **Space:** O(1)