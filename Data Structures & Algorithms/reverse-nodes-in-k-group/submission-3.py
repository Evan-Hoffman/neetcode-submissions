# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
    

        prevTail, lead = ListNode(0, head), head
        dummy = prevTail

        ct = 0

        while lead:
            ct += 1

            if ct % k == 0:
                prevHead, nextHead = prevTail.next, lead.next
                prev, cur = prevTail, prevTail.next

                while cur != nextHead:
                    temp = cur.next
                    cur.next = prev
                    prev = cur
                    cur = temp
                
                tmp = prevTail.next
                prevTail.next = prev
                prevTail = tmp
                prevTail.next = nextHead
                # prevHead.next = nextHead
                # prevTail.next = prev
                # prevTail = prevHead
                lead = nextHead

            else:
                lead = lead.next
            


        return dummy.next
            



        