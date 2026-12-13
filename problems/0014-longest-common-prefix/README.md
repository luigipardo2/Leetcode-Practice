# 14. Longest Common Prefix

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/longest-common-prefix/

**Topics:** String, Trie

## Problem

Given an array of strings `strs`, return the longest common prefix shared by
all of them. If there is no common prefix, return an empty string `""`.

**Example:** `["flower", "flow", "flight"]` → `"fl"`

## My Approach (Version 1, O(S))

I start by assuming the first word is the common prefix and shrink it as I
compare the first word to the rest.

## Complexity

- **Time:** O(S)
- **Space:** O(m)