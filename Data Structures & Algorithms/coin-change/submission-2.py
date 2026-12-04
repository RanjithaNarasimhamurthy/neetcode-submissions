class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF=float("inf")
        memo = [-1] * (amount + 1)
        def dfs(amount):
            if amount==0:
                return 0
            if amount < 0:
                return INF
            if memo[amount]!=-1:
                return memo[amount]
            best=INF
            for c in coins:
                best=min(best,1+dfs(amount-c))
            memo[amount]=best
            return best
        ans = dfs(amount)
        return -1 if ans == INF else ans