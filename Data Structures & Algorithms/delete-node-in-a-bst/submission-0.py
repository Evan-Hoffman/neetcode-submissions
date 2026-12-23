# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return
        
        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
            else:
                min_of_right_subtree = self.getMinKey(root.right)
                root.val = min_of_right_subtree
                root.right = self.deleteNode(root.right, min_of_right_subtree)
        
        return root
    
    def getMinKey(self, root: Optional[TreeNode]) -> int:
        curr = root

        while curr and curr.left:
            curr = curr.left
        
        return curr.val
        