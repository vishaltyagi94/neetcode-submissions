# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def mergetwo(self, l1: List[Optional[ListNode]], l2: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = newhead = ListNode()
        while l1 and l2:
            # print(l1.val, l2.val)
            if l1.val < l2.val:
                newhead.next = l1
                l1 = l1.next
            else:
                newhead.next = l2
                l2 = l2.next
            newhead = newhead.next
        if l1:
            newhead.next = l1
        if l2:
            newhead.next = l2
        # print(dummy.next.val)
        return dummy.next


    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not len(lists):
            return None
        i = 0
        while len(lists) > 1:
            mergedLists = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                
                l2 = lists[i+1] if i+1 < len(lists) else None
                
                mergedlist = self.mergetwo(l1, l2)
                mergedLists.append(mergedlist)
            lists = mergedLists
        
        return lists[0]
        