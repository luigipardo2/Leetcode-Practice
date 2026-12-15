# 88. Merge Sorted Array

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/merge-sorted-array/

**Topics:** Array, Two Pointers, Sorting

## Problem

Given two sorted arrays `nums1` and `nums2`, with `m` and `n` elements, merge
`nums2` into `nums1` in place so `nums1` becomes one sorted array. `nums1` has
length `m + n`, and its last `n` slots are placeholders for `nums2`'s elements.

**Example:** `nums1 = [1,2,3,0,0,0]`, `m = 3`, `nums2 = [2,5,6]`, `n = 3` → `[1,2,2,3,5,6]`

## My Approach (Version 1, O((m + n)^2))

My approach walks through nums1 from the front and inserts each num2 where
it belongs, popping a placeholder off the end to keep the length at m + n.
First, write tracks the next number in nums2 to place. Then, for each i,
stop once every nums2 number is placed. Real numbers are between 0 and
m + write - 1, and each insert shifts them one spot right, so i < m + write
checks whether nums[i] is real. If nums[i] ir real and bigger than the next
nums2, nums2[write] is inserted at i, write is incremented by one and a
placeholder 0 is popped. If i reaches the placeholders, every last nums2 left
is inserted and the placeholders are popped.

## (Version 2, O(m + n))

Fill nums1 from the end, where the placeholders are, always placing the largest
remaining number. i starts at the last real number in nums1, j at the last
number in nums2, and k at the last slot of nums 1. While nums2 still has
numbers, compare nums1[i] to nums2[j]. Write the bigger one into nums1[k], then
move that lists pointer back. Lastly, move k back after every write.

## Complexity

- **Time:** O((m + n))
- **Space:** O(1)