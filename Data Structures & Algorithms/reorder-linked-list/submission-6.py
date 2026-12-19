# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        ## [0, 1, 2, 3, 4, 5, 6]
        ##           s        f
        ## [0, 1, 2, 3, 6, 5, 4] reverse
        ##  h        s  
        

        
        if not head:
            return None

        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev, cur = None, slow.next

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        
        slow.next = prev
        
        
        first, second = head, slow

        ## [2, 4, 8, 6]
        ##  f  s  
        ## [2, 4, 6] [8, 6]
        ## [2, 8, 6] [4, 8, 6]
        ## [2, 8, 4, 8, 6] 
        ##        f  s
        ## [2, 8, 4, 6, 8, 6]
 

        while first != second:
            temp = first.next # [8, 6]
            to_move = second.next # [6]
            second.next = second.next.next # []
            first.next = to_move
            first.next.next = temp
            first = temp
        
