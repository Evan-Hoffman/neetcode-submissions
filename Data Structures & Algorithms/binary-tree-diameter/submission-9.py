# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        
        maxDiam = 0
        def dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            
            nonlocal maxDiam
        
            leftD = dfs(node.left)
            rightD = dfs(node.right)
            maxDiam = max(maxDiam, leftD + rightD)

            return 1 + max(leftD, rightD)
        
        dfs(root)
        return maxDiam