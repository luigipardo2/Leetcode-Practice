# 49. Group Anagrams

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/group-anagrams/

**Topics:** Array, Hash Table, String, Sorting

## Problem

Given an array of strings `strs`, group the anagrams together and return the
groups in any order.

**Example:** `["eat","tea","tan","ate","nat","bat"]` → `[["bat"],["nat","tan"],["ate","eat","tea"]]`

## My Approach (Version 1, O(n * k log k))

Anagrams contains the same letters, so sorting the letters of the words gives
the same results for each anagram. I then used the sorted string as the key
for a dictionary to group the words.

## (Version 2, O(n * k))

Instead of using sorted(), my code used Counter and uses the counts as the key 
for the dictionary. Frozenset turns Counter(word).items() into a hashable key.

## Complexity

- **Time:** O(n * k)
- **Space:** O(n * k)