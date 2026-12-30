# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        if root:
            if root.right:
                self.stack.append(root.right)
            self.stack.append(root)

        self.curr = root.left
        

    def next(self) -> int:
        while self.curr or self.stack:
            if self.curr:
                self.stack.append(self.curr.right)
                self.stack.append(self.curr)
                self.curr = self.curr.left
            else:
                self.curr = self.stack.pop()
                break
        toRet = self.curr.val
        self.curr = self.stack.pop() if self.stack else None
        return toRet
        

    def hasNext(self) -> bool:
        if self.curr or self.stack:
            return True
        return False
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()