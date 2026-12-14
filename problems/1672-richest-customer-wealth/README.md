# 1672. Richest Customer Wealth

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/richest-customer-wealth/

**Topics:** Array, Matrix

## Problem

Given an `m x n` grid `accounts` where `accounts[i][j]` is the amount of money
customer `i` has in bank `j`, return the wealth of the richest customer. A
customer's wealth is the sum of all their bank accounts.

**Example:** `[[1, 5], [7, 3], [3, 5]]` → `10`

## My Approach (Version 1, O(m * n))

My code adds up each customers bank account wealth and compares it to the highest
found so far. If its higher, it replaces it. Then it returns the wealth of the
wealthiest customer.

## Complexity

- **Time:** O(m * n)
- **Space:** O(1)