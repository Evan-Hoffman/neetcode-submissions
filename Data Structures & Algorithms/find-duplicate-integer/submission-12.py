class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        cur = nums[0]

        while nums[cur] != 0:
            temp = nums[cur]
            nums[cur] = 0
            cur = temp
        
        return cur
        