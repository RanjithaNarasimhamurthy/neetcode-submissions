class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        # seen=set()
        answer=0
        for r in range(len(prices)):
            if prices[r] < prices[l]:
                l = r
            # while prices[r] in seen:
            #     seen.remove(prices[l])
            #     l+=1
            # seen.add(prices[r])
            answer=max(answer,prices[r]-prices[l])
        return answer