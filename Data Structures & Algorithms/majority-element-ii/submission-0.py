class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res=[]
        n=Counter(nums)
        a=len(nums)
        for k,v in n.items():
            if v>(a/3):
                res.append(k)
        return res

