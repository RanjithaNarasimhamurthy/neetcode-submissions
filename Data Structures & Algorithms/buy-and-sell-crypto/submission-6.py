class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        answer=0
        for r in range(len(prices)):
            if prices[r] < prices[l]:
                l = r
            answer=max(answer,prices[r]-prices[l])
        return answer