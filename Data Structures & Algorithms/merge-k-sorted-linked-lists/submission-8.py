# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not len(lists):
            return None

        return self.divide(lists, 0, len(lists) - 1)
    
    def divide(self, lists, l, r):
        if l > r:
            return None
        if l == r:
            return lists[l]
        
        mid = (l+r) // 2
        left = self.divide(lists, l, mid)
        right = self.divide(lists, mid+1, r)

        return self.conquer(left, right)
    
    def conquer(self, l1, l2):
        curr = dummy = ListNode()

        while l1 and l2:
            if l1.val <= l2.val:
                dummy.next = l1
                
                l1 = l1.next
            else:
                dummy.next = l2
                
                l2 = l2.next
            dummy = dummy.next
        if l1:
            dummy.next = l1
        else:
            dummy.next = l2
        
        return curr.next
        