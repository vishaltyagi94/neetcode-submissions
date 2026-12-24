# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # curr = head
        newhead = head
        newList = ListNode(head.val)
        
        while head:
            curr = head
            temp = head.next
            while curr.next:
                prev = curr
                curr = curr.next
            
            if temp != curr and curr != head:
                
                head.next = curr
                prev.next = None
                curr.next = temp
                head = curr
                head = head.next
            else:
                return
        




        