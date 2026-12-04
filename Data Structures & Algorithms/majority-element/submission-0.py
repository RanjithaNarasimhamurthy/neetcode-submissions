class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        prevMap={} 
        for n in nums:
                prevMap[n] = prevMap.get(n, 0) + 1
            
        return max(prevMap, key=prevMap.get)