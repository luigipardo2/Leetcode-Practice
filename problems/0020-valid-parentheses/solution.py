class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in pairs.keys():
                if len(stack)==0 or stack[-1] != pairs[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0
            
            




# Quick local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.isValid("()"))       # expect True
    print(sol.isValid("()[]{}"))   # expect True
    print(sol.isValid("(]"))       # expect False
    print(sol.isValid("([)]"))     # expect False
    print(sol.isValid("{[]}"))     # expect True
    print(sol.isValid("("))        # expect False