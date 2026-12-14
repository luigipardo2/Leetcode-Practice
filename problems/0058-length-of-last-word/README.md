# 58. Length of Last Word

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/length-of-last-word/

**Topics:** String

## Problem

Given a string `s` of words separated by spaces, return the length of the last
word. A word is a maximal sequence of non-space characters. The string may have
leading or trailing spaces.

**Example:** `"   fly me   to   the moon  "` → `4`

## My Approach (Version 1, O(n))

My solution starts at the end of the string, going backwards. If it senses a non
space character, it starts counting the length of the word (the last word). Once 
there is another space or the string ends, it returns the length of the last word.

## Complexity

- **Time:** O(n)
- **Space:** O(1)