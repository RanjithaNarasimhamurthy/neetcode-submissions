class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res=defaultdict(int)
        for n in nums:
            # if n in res:
                res[n]+=1
        # print(sorted(res.items(),reverse=True))
        sorted_keys=sorted(res,key=res.get, reverse=True)
        return sorted_keys[:k]