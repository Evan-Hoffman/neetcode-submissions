# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev, lead = dummy, head

        while n:
            lead = lead.next
            n -= 1

        # if not lead and not n:
        #     return head.next
        
        while lead:
            lead = lead.next
            prev = prev.next
        
        prev.next = prev.next.next

        return dummy.next

        