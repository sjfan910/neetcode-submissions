class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = {")":"(","]":"[","}":"{"}
        
        for close in s:
            if close in close_to_open:
                if stack[-1] == close_to_open[close] and stack:
                    stack.pop()
            stack.append(close)
        if not stack:
            return True
        return False