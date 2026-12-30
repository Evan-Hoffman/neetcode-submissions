# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ##Iterative DFS
        stack = [(root, False)] ## (node, bool (visited t/f))
        res = []

        while stack:
            curr, visited = stack.pop()

            if curr:
                if visited:
                    res.append(curr.val)
                
                else:
                    stack.append((curr, True))
                    stack.append((curr.right, False))
                    stack.append((curr.left, False))
        
        return res

        ##Recursive:
        # res = []

        # def dfs(node):
        #     if not node:
        #         return
            
        #     dfs(node.left)
        #     dfs(node.right)
        #     res.append(node.val)
        
        # dfs(root)
        # return res
        