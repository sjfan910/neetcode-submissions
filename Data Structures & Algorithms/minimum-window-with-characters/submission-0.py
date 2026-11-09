def checkSub(window, t):
    for i in t:
        if window.get(i, 0) < t[i]:
            return False
    return True
    
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        shortest = s
        t = dict(Counter(t))
        start = 0
        end = start
        window = dict(Counter(s[start:end])) #empty window
        
        if checkSub(dict(Counter(shortest)), t) == False or not t:
            return ""
        
        while end < len(s) or checkSub(window,t):
            if checkSub(window,t):
                shortest = min([shortest, s[start:end]], key=len)
                start += 1
                window[s[start-1]] -= 1
            else:
                window[s[end]] = window.get(s[end],0)+1
                end += 1
                
        return shortest