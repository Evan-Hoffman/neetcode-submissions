# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = None
        ct = k
        def dfs(node: Optional[TreeNode]):
            nonlocal res, ct

            if not node:
                return
            
            dfs(node.left)
            if ct == 0:
                return
                
            ct -= 1
            if ct == 0:
                res = node.val
                return
            
            dfs(node.right)
            
        
        dfs(root)
        return res
        

        

        