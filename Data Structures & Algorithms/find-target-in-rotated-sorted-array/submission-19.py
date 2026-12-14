class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1 ## 0, 2

        ## nums=[5,1,3]


        while lo <= hi:
            mid = lo + (hi - lo) // 2 ## 1, 
            
            if nums[mid] == target:
                return mid
            ##we are in left array
            if nums[mid] > nums[0]:
                if target > nums[mid] or (target < nums[mid] and target < nums[0]):
                    lo = mid + 1
                else:
                    hi = mid - 1
            ##we are in right array
            elif nums[mid] < nums[0]:
                if target > nums[mid] and target < nums[0]:
                    lo = mid + 1
                else:
                    hi = mid - 1
            else:
                lo = mid + 1

        
        return -1



        