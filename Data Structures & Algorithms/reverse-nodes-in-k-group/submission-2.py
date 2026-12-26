# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        cur = head
        count = 0
        while cur and count < k:
            cur = cur.next
            count += 1
        # print(cur.val)

        if count == k:
            cur = self.reverseKGroup(cur, k)
            while count > 0:
                tmp = head.next # head = 1, head.next = 2, cur = 4, tmp = 2;;;;;; head = 2, head.next = 3, cur = 1, tmp = 3
                head.next = cur # cur = 4, head.next => 1->4;;;;;;; cur = 1, head.next => 2->1
                cur = head # cur = 1;;;;;;;;;;; cur = 2
                head = tmp # head = 2;;;;;;;;;;; head = 3
                count -= 1

            head = cur

        return head