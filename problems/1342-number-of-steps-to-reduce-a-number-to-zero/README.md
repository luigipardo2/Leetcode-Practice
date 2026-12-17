# 1342. Number of Steps to Reduce a Number to Zero

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/

**Topics:** Math, Bit Manipulation

## Problem

Given an integer `num`, return the number of steps to reduce it to zero. In each
step, if the number is even, divide it by 2; otherwise, subtract 1.

**Example:** `14` → `6`

## My Approach (Version 1, O(log n))

My approach uses 0 as a base case and returns num. If a number is even, return 1 plus
a recursive call on the number divided by 2, else it returns 1 plus a recursive call on
the number minus 1. The recursive call just calls the function again on the result after
the mathematical operation on num while the return 1 keeps count of the steps.

## Complexity

- **Time:** O(log n)
- **Space:** O(log n)