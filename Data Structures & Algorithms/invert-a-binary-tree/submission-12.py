# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        ## Recursive, DFS
        # if not root:
        #     return
        
        # self.invertTree(root.left)
        # self.invertTree(root.right)
        # root.left, root.right = root.right, root.left
        # return root 

        ##Iterative DFS
        stack = [root]

        while stack:
            node = stack.pop()
            if node:
                node.left, node.right = node.right, node.left
                stack.append(node.left)
                stack.append(node.right)
        
        return root

        ##BFS
        # q = deque([root])

        # while q:
        #     node = q.popleft()
        #     if node:
        #         node.left, node.right = node.right, node.left
        #         q.append(node.left)
        #         q.append(node.right)
        
        # return root