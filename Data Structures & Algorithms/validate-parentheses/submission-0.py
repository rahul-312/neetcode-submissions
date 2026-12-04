class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        lookups = {")":"(","}":"{","]":"["}

        for i in s:
            if i in lookups.values():
                stack.append(i)
            elif stack and lookups[i] == stack[-1]:
                stack.pop()
            else:
                return False
        
        return stack == []