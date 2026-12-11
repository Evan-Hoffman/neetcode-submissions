class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #[1,2,1,0,4,2,6]
        # if k == 1:
        #     return nums

        res = []
        q = collections.deque()

        for i in range(len(nums)):
            # if not q or q[0] >= nums[i]:
            #     q.append(nums[i])
            while q and q[0] < nums[i]:
                q.popleft()
            while q and q[-1] < nums[i]:
                q.pop()
            q.append(nums[i])
            
            if i >= k - 1:
                res.append(q[0])
                if nums[max(0, i - k + 1)] == q[0]:
                    q.popleft()
        
        return res
        