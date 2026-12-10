class Solution:
    def minWindow(self, s: str, t: str) -> str:
        targets = Counter(t)
        outstanding = set(t)
        window = {}

        result = ""

        l, r = 0, 0

        while r < len(s):
            if s[r] in targets:
                window[s[r]] = window.get(s[r], 0) + 1
                if window[s[r]] == targets[s[r]]:
                    outstanding.remove(s[r])

                    while not outstanding:
                        if result == "" or (r - l + 1) < len(result):
                            result = s[l:r + 1]
                        
                        if s[l] in targets:
                            window[s[l]] -= 1
                            if window[s[l]] < targets[s[l]]:
                                outstanding.add(s[l])
                        
                        l += 1        
            r += 1
        
        return result