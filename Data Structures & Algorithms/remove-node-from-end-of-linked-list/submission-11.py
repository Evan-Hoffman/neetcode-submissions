# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        lead = head
        ct = n
        while lead and ct:
            lead = lead.next
            ct -= 1

        if not lead and not ct:
            return head.next
        
        prev = head

        while lead.next:
            lead = lead.next
            prev = prev.next
        
        prev.next = prev.next.next

        return head

        