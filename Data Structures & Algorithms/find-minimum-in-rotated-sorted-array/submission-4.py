class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1 ## 4, 3

        ## nums=[4,5,6,7]

        while lo <= hi:
            mid = lo + (hi - lo) // 2 ## 1, 2, 3

            ##is mid in the left sorted array or the right?

            ##left
            if nums[mid] >= nums[0]:
                lo = mid + 1
            
            ##right
            elif nums[mid] < nums[0]:
                hi = mid - 1
        
        return nums[lo] if lo < len(nums) else nums[0]


        