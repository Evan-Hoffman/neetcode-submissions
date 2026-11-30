"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        nodeMap = defaultdict(Node)

        cur = head
        while cur:
            copyNode = Node(cur.val)
            nodeMap[cur] = copyNode
            cur = cur.next
        
        cur = head
        while cur:
            if cur.next:
                nodeMap[cur].next = nodeMap[cur.next]
            if cur.random:
                nodeMap[cur].random = nodeMap[cur.random]
            cur = cur.next

        return nodeMap[head]        