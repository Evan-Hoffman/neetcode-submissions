# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ##Iterative DFS
        stack = [root]
        res = []
        cur = None

        while cur or stack:
            if cur:
                res.append(cur.val)
                stack.append(cur.right)
                cur = cur.left

            else:
                cur = stack.pop()
        
        return res


        ##Recursive
        # res = []
        # def dfs(node):
        #     if not node:
        #         return
            
        #     nonlocal res
        #     res.append(node.val)
        #     dfs(node.left)
        #     dfs(node.right)
        
        # dfs(root)
        # return res
        

        