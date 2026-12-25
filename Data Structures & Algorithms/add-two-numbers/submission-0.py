# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = l1
        cur2 = l2
        head = curr = ListNode(0)
        prev = None
        carry = 0
        while cur1 or cur2:
            if cur1 and cur2:
                total = cur1.val + cur2.val
                cur1 = cur1.next
                cur2 = cur2.next
            elif cur1:
                total = cur1.val
                cur1 = cur1.next
            else:
                total = cur2.val
                cur2 = cur2.next
            total += head.val
            # print("before ", total)
            head.val = total % 10
            # print(total)
            carry = total // 10
            # print(carry)
            if cur1 or cur2 or carry>0:
                head.next = ListNode(carry)
                head = head.next
            
        return curr
            