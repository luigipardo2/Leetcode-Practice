# 20. Valid Parentheses

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/valid-parentheses/

**Topics:** String, Stack

## Problem

Given a string `s` containing only the characters `()[]{}`, return `true` if every
opening bracket is closed by the same type of bracket, in the correct order.

**Example:** `"{[]}"` → `true`, `"([)]"` → `false`

## My Approach (Version 1, O(n))

My code uses a stack to keep track of all of the opening brackets that have not been
closed. Each open bracket must be closed by the next character. The code loops through
each character. if its an open bracket, it places it on the stack. If its a closing
bracker:
- if the stack is empty, it return False
- if the top of the stack doesnt match, returns False
- otherwise, pops the opener and that pair is matched.
At the end of my code, the function only returns True if the stack is empty.

## (Version 2, O(n))

Same stack approach but the if/elif chain is replaced with a dictionary. Although the
complexities did not improve, its a much cleaner approach.

## Complexity

- **Time:** O(n)
- **Space:** O(n)