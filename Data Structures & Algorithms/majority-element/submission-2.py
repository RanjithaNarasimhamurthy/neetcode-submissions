class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ans=Counter(nums)
        return max(ans, key=ans.get)