class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        m=defaultdict(int)
        for n in nums:
                m[n]+=1
            
        return max(m,key=m.get)

            
        