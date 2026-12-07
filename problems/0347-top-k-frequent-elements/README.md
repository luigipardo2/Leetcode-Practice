# 347. Top K Frequent Elements

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/top-k-frequent-elements/

**Topics:** Array, Hash Table, Sorting, Heap (Priority Queue), Bucket Sort, Counting

## Problem

Given an integer array `nums` and an integer `k`, return the `k` most frequent
elements, in any order. The answer is guaranteed to be unique.

**Example:** `nums = [1,1,1,2,2,3]`, `k = 2` → `[1, 2]`

## My Approach (Version 1, O(n log n))

My code counts the frequency of each number, sorts the numbers by count from highest
to lowest, and lastly retrns the first k numbers.

## (Version 2, O(n))

My code now uses bucket sort. Each bucket index is a count and the bucket holds the 
numbers that appear that many times. The code then starts adding numbers into 
result and returns it once it has k numbers.

## Complexity

- **Time:** O(n)
- **Space:** O(n)