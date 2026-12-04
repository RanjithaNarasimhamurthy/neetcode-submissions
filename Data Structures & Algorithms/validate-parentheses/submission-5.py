class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        match={'}':'{',')':'(',']':'['}
        for n in s:
            if n in match:
                if not stack or stack.pop()!= match[n]:
                    return False
                
                    
            else:
                stack.append(n)
                
        return not stack