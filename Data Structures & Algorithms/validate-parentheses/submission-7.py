class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = {")":"(","]":"[","}":"{"}
        
        for close in s:
            if close in close_to_open:
                if stack and stack[-1] == close_to_open[close]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(close)
        if not stack:
            return True
        return False