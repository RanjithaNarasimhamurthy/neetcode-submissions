class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
       #leftbias can be true or false if false we are assuming rightbias meaning we will have our result in the right half
        left = self.BinSearch(nums,target,True)
        right= self.BinSearch(nums,target,False)
        return [left,right]
    def BinSearch(self,nums,target,leftBias):
            l,r=0,len(nums)-1
            i=-1
            while l<=r:
                m=(l+r)//2
                if target>nums[m]:
                    l=m+1
                elif target<nums[m]:
                    r=m-1
                else:
                    i=m
                    if leftBias:
                        r=m-1
                    else:
                        l=m+1
            return i

                

