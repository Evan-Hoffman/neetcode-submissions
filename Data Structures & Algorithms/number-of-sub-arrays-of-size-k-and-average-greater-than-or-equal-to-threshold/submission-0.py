class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        result = 0
        runningSum = 0

        L, R = 0, 0

        while R < len(arr):
            runningSum += arr[R]
            if R - L < k - 1:
                R += 1
            
            else:
                avg = runningSum / k
                if avg >= threshold:
                    result += 1
                runningSum -= arr[L]
                L += 1
                R += 1
        
        return result
            
        