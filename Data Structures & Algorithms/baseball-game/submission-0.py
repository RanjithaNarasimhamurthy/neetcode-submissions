class Solution:
    def calPoints(self, operations: List[str]) -> int:
        s=[]
        res=0
        for i in operations:
            if i == "+":
                s.append(s[-1]+s[-2])
                print(s)
            elif i=="C":
                s.pop()
            elif i=="D":
                s.append(s[-1]*2)
            else:
                s.append(int(i))
        for n in s:
            res+=n
        return res
