# 121. Best Time to Buy and Sell Stock

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

**Topics:** Array, Dynamic Programming, Sliding Window

## Problem

Given an array `prices` where `prices[i]` is the price of a stock on day `i`,
choose one day to buy and a later day to sell to maximize profit. Return the
maximum profit, or `0` if no profit is possible.

**Example:** `prices = [7, 1, 5, 3, 6, 4]` → `5` (buy at 1, sell at 6)

## My Approach (Version 1, O(n^2))

My code checks every possible buy/sell pair and keeps the biggest profit by
looping through each day and comparing it to every other day after it. If a
bigger profit was found, it saves it. After looping through all combinations,
the code returns the biggest profit.

## Complexity

- **Time:** O(n^2)
- **Space:** O(1)