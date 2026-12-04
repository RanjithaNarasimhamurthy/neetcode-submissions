class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        # memo[i]: ways to decode s[i:], -1 means not computed yet
        memo = [-1] * (n + 1)

        def dfs(i):
            # reached the end exactly: one valid way
            if i == n:
                return 1
            # a leading zero can't start a letter
            if s[i] == "0":
                return 0
            if memo[i] != -1:
                return memo[i]
            # take one digit
            ways = dfs(i + 1)
            # take two digits if they make 10 to 26
            if i + 1 < n and s[i:i + 2] <= "26":
                ways += dfs(i + 2)
            memo[i] = ways
            return ways

        return dfs(0)
        # n=len(s)
        # memo=[-1]*(n+1)
        # def dfs(i):
        #     if i == n:
        #         return 1
        #     if s[i]=="0":
        #         return 0
        #     if memo[i] != -1:
        #         return memo[i]
        #     ways=dfs(i+1)
        #     if i+1<n and s[i:i+2]<="26":
        #         ways+=dfs(i+2)
        #     memo[i]=ways
        #     return ways
        # return dfs(0)
            
