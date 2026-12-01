# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        while len(lists) > 1:
            new_lists = []
            while len(lists) >= 2:
                l1, l2 = lists.pop(), lists.pop()
                new_lists.append(self.mergeLists(l1, l2))
            
            if lists:
                new_lists.append(lists.pop())
            
            lists = new_lists
        
        return lists[0]

    def mergeLists(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode()
        cur = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1
                cur = cur.next
                l1 = l1.next
            else:
                cur.next = l2
                cur = cur.next
                l2 = l2.next
        
        if l1:
            cur.next = l1
        
        if l2:
            cur.next = l2
        
        return dummy.next

        