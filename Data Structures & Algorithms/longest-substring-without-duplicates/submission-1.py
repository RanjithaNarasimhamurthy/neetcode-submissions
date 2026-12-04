class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r=0,0
        seen=set()
        maxlen=0
        for r in range(len(s)):
            c = s[r]

            while c in seen:
                seen.remove(s[l])
                l += 1

            seen.add(c)

            maxlen = max(maxlen, r - l + 1)
        return maxlen
