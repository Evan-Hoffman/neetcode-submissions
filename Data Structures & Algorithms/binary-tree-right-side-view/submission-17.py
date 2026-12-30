# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ##DFS:
        res = []

        def dfs(node, depth):
            nonlocal res

            if not node:
                return
            
            if depth == len(res):
                res.append(node.val)
            
            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)
        
        dfs(root, 0)
        return res
        

        ##BFS:
        # res = []
        # q = deque([root])

        # while q:
        #     rightSide = None
        #     qLen = len(q)

        #     for i in range(qLen):
        #         node = q.popleft()
        #         if node:
        #             rightSide = node
        #             q.append(node.left)
        #             q.append(node.right)
        #     if rightSide:
        #         res.append(rightSide.val)
        # return res

        