class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        res=[1]*n
        left=1
        #calculate the product to the left of number
        for i in range(n):
            res[i]=left
            left*=nums[i]
        right=1
        #calculate the product to the right of the numbers
        for i in range(n-1,-1,-1):
            res[i]*=right
            right*=nums[i]
        return res