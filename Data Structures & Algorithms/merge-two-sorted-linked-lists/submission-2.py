# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        curr = node = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                node.next = list1
                list1 = list1.next
            else:
                node.next = list2
                list2 = list2.next
            node = node.next
        
        node.next = list1 or list2

        return curr.next

        # head1, head2 = list1, list2
        # if not head1 or not head2:
        #     if head1:
        #         return head1
        #     else:
        #         return head2
        # else:
        #     if head1.val <= head2.val:
        #         finalhead = head1
        #         head1 = head1.next
        #     else:
        #         finalhead = head2
        #         head2 = head2.next
        
        # curr = finalhead
        # while head1 or head2:
            
        #     if head1 and head2:
                
        #         if head1.val <= head2.val:
        #             curr.next = head1
        #             head1 = head1.next
        #         else:
        #             curr.next = head2
        #             head2 = head2.next
        #     elif head1:
        #         curr.next = head1
        #         break
        #     else:
        #         curr.next = head2
        #         break
            
        #     curr = curr.next
            
        # return finalhead