class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        # memo[l][r]: is s[l..r] a palindrome, -1 means not computed yet
        memo = [[-1] * n for _ in range(n)]

        def is_pal(l, r):
            # empty or single character is always a palindrome
            if l >= r:
                return True
            if memo[l][r] != -1:
                return memo[l][r]
            # outer letters match and the inside is a palindrome
            memo[l][r] = (s[l] == s[r]) and is_pal(l + 1, r - 1)
            return memo[l][r]

        best_l, best_len = 0, 1
        for l in range(n):
            for r in range(l, n):
                # only check if it would beat the current best
                if r - l + 1 > best_len and is_pal(l, r):
                    best_l, best_len = l, r - l + 1
        return s[best_l:best_l + best_len]