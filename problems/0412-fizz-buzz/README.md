# 412. Fizz Buzz

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/fizz-buzz/

**Topics:** Math, String, Simulation

## Problem

Given an integer `n`, return a list of strings for each number from 1 to `n`:
`"FizzBuzz"` if divisible by 3 and 5, `"Fizz"` if divisible by 3, `"Buzz"` if
divisible by 5, and otherwise the number as a string.

**Example:** `n = 5` → `["1", "2", "Fizz", "4", "Buzz"]`

## My Approach (Version 1, O(n))

My code iterates through every number from 1 to n, and checks if the number is 
divisible by 3, 5, both, or none using %. My code then appends the appropriate
string based on that.

## Complexity

- **Time:** O(n)
- **Space:** O(n)