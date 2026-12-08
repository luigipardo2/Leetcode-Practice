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

## (Version 2, O(n))

This version only iterates through the prices once, keeping track of the cheapest 
price seen so far. For each price, I calculate the profit from buying at the cheapest
price I've seen and selling it today, and keep it if it's bigger. I then check if today's
price is the cheapest I've seen and "buy" it if it is. Because the best profit is saved as
I go, this covers the edge case where the cheapest price is the last price seen 
(like `[2, 4, 1]`). The new low doesn't erase the profit I already found.

## Complexity

- **Time:** O(n)
- **Space:** O(1)