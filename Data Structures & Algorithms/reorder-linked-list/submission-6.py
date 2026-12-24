# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # curr = head
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        prev = None
        slow.next = None
        
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        newhead, tail = head, prev
        while tail:
            tmp1, tmp2 = newhead.next, tail.next
            newhead.next = tail
            tail.next = tmp1
            newhead, tail = tmp1, tmp2
            # tmp = newhead.next
            # newhead.next = tail
            # tmp2 = tail.next
            # tail.next = tmp
            # tail = tmp2
            # newhead = tmp
        
            


        