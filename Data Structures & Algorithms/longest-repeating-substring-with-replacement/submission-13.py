class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ## L and R pointer at the start, a freqs map (char: ct), maxInWindow (ct, char)
        ## for R:
        ##      add/incr s[R] to freqs[]
        ##      if freqs[s[R]] >= maxInWindow[0] and s[R] != maxInWindow[1]:
        ##          maxInWindow = (freqs[s[R]], s[R])
        ##      while (R - L + 1 - k) > maxInWindow[0]:
        ##          freqs[s[L]] -= 1
        ##          L += 1

        freqs = {} 
        L = 0
        maxInWindow = (0, 'a')

        for R in range(len(s)): # 2
            freqs[s[R]] = freqs.get(s[R], 0) + 1 #{'X': 1, 'Y': 2}
            if freqs[s[R]] > maxInWindow[0]: # 2 > 1
                maxInWindow = (freqs[s[R]], s[R]) # (2, 'Y')
            while (R - L + 1 - k) > maxInWindow[0]: # 0 > 1
                freqs[s[L]] -= 1
                L += 1
        
        return R - L + 1
        