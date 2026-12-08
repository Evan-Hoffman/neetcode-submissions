class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        curMin = float("inf")
        curSum = 0
        L = 0

        for R in range(len(nums)):
            curSum += nums[R]

            while curSum >= target:
                curMin = min(curMin, R - L + 1)
                curSum -= nums[L]
                L += 1
        
        return 0 if curMin == float("inf") else curMin
        