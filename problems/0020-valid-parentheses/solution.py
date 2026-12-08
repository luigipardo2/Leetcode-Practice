class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in "{([":
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                if c == "]":
                    if stack[-1] != "[":
                        return False
                elif c == "}":
                    if stack[-1] != "{":
                        return False
                elif c == ")":
                    if stack[-1] != "(":
                        return False
                stack.pop()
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