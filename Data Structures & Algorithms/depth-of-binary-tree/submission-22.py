# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        ## DFS
        # if not root:
        #     return 0
        
        # return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

        ## Iterative DFS:
        
        # stack = [(root, 1)] ## (node, depth)
        # maxDepth = 0

        # while stack:
        #     node, depth = stack.pop()
        #     if node:
        #         maxDepth = max(maxDepth, depth)
        #         stack.append((node.left, depth + 1))
        #         stack.append((node.right, depth + 1))
        
        # return maxDepth

        ## BFS:
        if not root:
            return 0
        q = deque([root])

        depth = 0

        while q:
            depth += 1
            for i in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return depth




        