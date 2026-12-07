# 11. Container With Most Water

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/container-with-most-water/

**Topics:** Array, Two Pointers, Greedy

## Problem

Given an array `height` where each value is the height of a vertical line at
that index, choose two lines that, together with the x-axis, form a container
holding the most water. Return the maximum amount of water.

**Example:** `height = [1,8,6,2,5,4,8,3,7]` → `49`

## My Approach (Version 1, O(n))

My code uses two pointers starting at both ends (the widest possible container),
and then calculates area. If the area is greater than the one currently saved, it
replaces it. Then the pointers values are compared to see which vertical line is
shorter. The shorter one's pointer must move inward and the process is repeated
until the pointers meet. The final area stored is the max.

## Complexity

- **Time:** O(n)
- **Space:** O(1)