class Solution:
    def isValid(self, s: str) -> bool:
        stack = { "]":"[","}":"{",")":"("}
        res =[]
        for c in s:
            if c in stack.values():
                res.append(c)
            elif c in stack.keys() and res and res[-1]==stack[c]:
                res.pop()
            else:
                return False
            
        return len(res) == 0
                