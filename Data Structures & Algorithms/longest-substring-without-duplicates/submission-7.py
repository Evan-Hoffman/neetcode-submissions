class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        curMax = 0

        L = 0

        for R in range(len(s)):
            newChar = s[R]
            while newChar in charSet:
                charSet.remove(s[L])
                L += 1
            
            charSet.add(newChar)
            curMax = max(curMax, len(charSet))
        
        return curMax

        