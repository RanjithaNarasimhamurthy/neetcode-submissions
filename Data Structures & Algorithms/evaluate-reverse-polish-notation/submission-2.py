class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        s=[]
        for i in tokens:
            if i=="+":
                s.append(s.pop()+s.pop())
            elif i=="-":
                b, a = s.pop(), s.pop()
                s.append(a - b)
            elif i =="*":
                s.append(s.pop()*s.pop())
            elif i =="/":
                b, a = s.pop(), s.pop()
                s.append(int(a / b))
            else:
                s.append(int(i))
        return s[-1]
