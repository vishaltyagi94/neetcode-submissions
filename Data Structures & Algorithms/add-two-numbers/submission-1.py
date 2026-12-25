# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        head = curr = ListNode(0)
        carry = 0
        while l1 or l2:
            if l1 and l2:
                total = l1.val + l2.val
                l1 = l1.next
                l2 = l2.next
            elif l1:
                total = l1.val
                l1 = l1.next
            else:
                total = l2.val
                l2 = l2.next
            total += head.val
            # print("before ", total)
            head.val = total % 10
            # print(total)
            carry = total // 10
            # print(carry)
            if l1 or l2 or carry>0:
                head.next = ListNode(carry)
                head = head.next
            
        return curr
            