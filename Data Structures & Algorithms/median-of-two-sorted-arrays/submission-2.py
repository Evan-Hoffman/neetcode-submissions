class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n = len(nums1) + len(nums2) ## 4
        mid = n // 2 ## 2

        if len(nums2) < len(nums1):
            temp = nums1
            nums1 = nums2
            nums2 = temp


        l, r = 0, len(nums1) - 1 ## 0, 1

        while True:
            m1 = (r + l) // 2 ## 0
            m2 = mid - m1 - 2 ## 0

            left1 = nums1[m1] if m1 >= 0 else float("-inf") # 0
            right1 = nums1[m1 + 1] if m1 + 1 < len(nums1) else float("inf") # 0
            left2 = nums2[m2] if m2 >= 0 else float("-inf") # 0 
            right2 = nums2[m2 + 1] if m2 + 1 < len(nums2) else float("inf") # 0

            if left1 <= right2 and left2 <= right1:
                if n % 2 == 0:
                    return (max(left1, left2) + min(right1, right2)) / 2
        
                else:
                    return min(right2, right1)

            elif left1 > right2:
                r = m1 - 1
            else:
                l = m1 + 1
            
        
        


        