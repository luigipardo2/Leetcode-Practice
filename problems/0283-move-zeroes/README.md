# 283. Move Zeroes

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/move-zeroes/

**Topics:** Array, Two Pointers

## Problem

Given an integer array `nums`, move all `0`s to the end while keeping the
relative order of the non-zero elements. This must be done in place without
making a copy of the array.

**Example:** `[0, 1, 0, 3, 12]` → `[1, 3, 12, 0, 0]`

## My Approach (Version 1, O(n^2))

My version iterates through the whole list, keeping the index of all zeroes in
a new list. For each saved index, that index is popped and count is incremented
by 1, mainly because now the indexes are changing by 1, so the next pop will be
at the index minus the count to account for the shift of the list indexes.

## (Version 2, O(n))

My second version uses a pointer called write that marks the next spot where a
non zero number should be put. This way, all non zero numbers get written at the
start of the list. Then, from write, we add all of the zeroes until the end of the
list. Writing over the pointer is safe due to i being ahead of write, thus numbers
are read before they are overwritten. 

## Complexity

- **Time:** O(n)
- **Space:** O(1)