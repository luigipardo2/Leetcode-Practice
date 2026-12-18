# 50. Pow(x, n)

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/powx-n/

**Topics:** Math, Recursion

## Problem

Implement `pow(x, n)`, which calculates `x` raised to the power `n`. `x` is a
decimal number and `n` is an integer, which can be negative.

**Example:** `x = 2.0`, `n = -2` → `0.25`

## My Approach (Version 1, O(n))

My approach has a base case of if n == 0, return 1 because any number to the power'
of 0 is 1. Next, I handle negative exponents by returning recursively 1 / x^n. Lastly,
I handled normal cases recursively by multiplying x by a recursive call of the function 
with x and subtracting 1 from n. This ensures that both negative or positive n's will
be called as many times as needed until the correct answer for x to the power of n is
returned.

## Complexity

- **Time:** O(n)
- **Space:** O(n)