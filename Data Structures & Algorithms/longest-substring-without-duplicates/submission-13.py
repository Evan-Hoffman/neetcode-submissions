class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = {}
        curMax = 0

        L = 0

        for R in range(len(s)):
            newChar = s[R]
            if newChar in charSet:
                L = max(charSet[newChar] + 1, L)
            
            charSet[newChar] = R
            curMax = max(curMax, R - L + 1)
        
        return curMax

        