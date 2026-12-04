class Solution:
    def countSubstrings(self, s: str) -> int:
        n=len(s)
        memo=[[-1]*n for _ in range(n)]
        def is_pali(l,r):
            if l>=r:
                return True
            if memo[l][r]!=-1:
                return memo[l][r]
            memo[l][r]= (s[l]==s[r])and is_pali(l+1,r-1)
            return memo[l][r]
        count=0
        for l in range(n):
            for r in range(l,n):
                if is_pali(l,r):
                    count+=1
        return count