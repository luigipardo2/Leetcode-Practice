# 387. First Unique Character in a String

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/first-unique-character-in-a-string/

**Topics:** Hash Table, String, Queue, Counting

## Problem

Given a string `s`, find the first character that does not repeat anywhere in
the string and return its index. If no such character exists, return `-1`.

**Example:** `"loveleetcode"` → `2`

## My Approach (Version 1, O(n))

My solution counts how many times each character appears in the given string using
a dictionary. Then, it loops through seen.items() and looks for the first value of 
one. Since python remembers the order in which keys are added to a dictionary, this
works. Lastly, it returns the index of the character. If no character has a value
of 1, -1 is returned instead. 

## Complexity

- **Time:** O(n)
- **Space:** O(1)