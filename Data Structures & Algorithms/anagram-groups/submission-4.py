class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            # if key in res:
            res[key].append(word)
        return list(res.values())  
             
        