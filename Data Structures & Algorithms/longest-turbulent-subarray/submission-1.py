class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        if len(arr) == 1:
            return 1
        
        L = 0

        curMax = 1

        greater = True

        for R in range(1, len(arr)):
            if arr[R] == arr[R - 1]:
                L = R
            else:
                if L == R - 1:
                    if arr[R] < arr[L]:
                        greater = False
                
                if (greater and arr[R] > arr[R - 1]) or (not greater and arr[R] < arr[R - 1]):
                    curMax = max(curMax, R - L + 1)
                    greater = not greater
                                
                else:
                    L = R - 1
        
        return curMax





        