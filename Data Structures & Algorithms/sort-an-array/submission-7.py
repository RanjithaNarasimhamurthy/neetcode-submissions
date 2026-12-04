class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # Selection sort: O(n**2),O(1)
        # for i in range(len(nums)-1):
        #     min_idx=i
        #     for j in range(i+1,len(nums)):
        #         if nums[j]<nums[min_idx]:
        #             min_idx=j
        #     nums[i],nums[min_idx]=nums[min_idx],nums[i]
        # return nums
        #bubble sort O(n**2),O(1)
        # for i in range(len(nums)):
        #     swapped=False
        #     for j in range(0,len(nums)-i-1):
        #         #the last i values are sorted
        #         if nums[j]>nums[j+1]:
        #             nums[j],nums[j+1]=nums[j+1],nums[j]
        #             swapped=True
        #     if swapped == False:
        #             break
        # return nums
        # quicksort
        if len(nums)<=1:
            return nums
        mid=len(nums)//2
        left= self.sortArray(nums[:mid])
        right =self.sortArray(nums[mid:])
        return self.merge(left,right)
    def merge(self,left,right):
        res=[]
        i=j=0
        while i < len(left) and j < len(right):
            if left[i]<right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        res.extend(left[i:])
        res.extend(right[j:])
        return res