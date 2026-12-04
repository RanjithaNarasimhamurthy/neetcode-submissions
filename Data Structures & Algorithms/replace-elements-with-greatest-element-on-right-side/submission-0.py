class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        if len(arr) == 0:
            return []
        
        i = len(arr) - 1
        max_so_far = -1
        
        while i >= 0:
            current = arr[i]
            arr[i] = max_so_far
            max_so_far = max(max_so_far, current)
            i -= 1
        
        return arr