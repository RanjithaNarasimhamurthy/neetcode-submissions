class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        count1 = {}

        for c in s1:
            count1[c] = count1.get(c, 0) + 1

        l = 0
        r = len(s1)

        while r <= len(s2):

            window = s2[l:r]

            count2 = {}
            for c in window:
                count2[c] = count2.get(c, 0) + 1

            if count1 == count2:
                return True

            l += 1
            r += 1

        return False