class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freqs = [0] * 26
        window_freqs = [0] * 26
        n = len(s1)

        for c in s1:
            as_int = ord(c) - ord('a')
            s1_freqs[as_int] += 1
        
        L = 0

        for R in range(len(s2)):
            as_int = ord(s2[R]) - ord('a')
            window_freqs[as_int] += 1
            if R - L + 1 > n:
                window_freqs[ord(s2[L]) - ord('a')] -= 1
                L += 1
            
            if window_freqs == s1_freqs:
                return True
        
        return False

        