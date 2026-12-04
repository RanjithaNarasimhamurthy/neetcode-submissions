class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=len(nums)
        memo=[None]*n
        def dfs(i):
            if memo[i] is not None:
                return memo[i]
            x=nums[i]
            if i==0:
                memo[i]=(x,x)
                return memo[i]
            prev_max,prev_min=dfs(i-1)
            options=(x,x*prev_max,x*prev_min)
            memo[i] = (max(options), min(options))
            return memo[i]

        best = nums[0]
        # ascending order keeps every dfs call one level deep
        for i in range(n):
            best = max(best, dfs(i)[0])
        return best

