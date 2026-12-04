class Solution:
    def lengthOfLIS(self, nums):
        n = len(nums)
        memo = [-1] * n

        def dfs(i):
            if memo[i] != -1:
                return memo[i]
            
            best = 1
            for j in range(i + 1, n):    
                if nums[j] > nums[i]:
                    best = max(best, 1 + dfs(j))
            memo[i] = best
            return best
        return max(dfs(i) for i in range(n - 1, -1, -1))