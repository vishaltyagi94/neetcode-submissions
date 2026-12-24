# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        left = right = head
        i = 0
        while i < n:
            i += 1
            right = right.next
        
        prev = None
        while right:
            right = right.next
            prev = left
            left = left.next

        
        if prev == None:
            head = head.next
        else:
            prev.next = prev.next.next
        
        return head