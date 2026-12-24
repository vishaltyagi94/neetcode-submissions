# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        i = 0
        prev = None
        length = 0
        while curr:
            length += 1
            curr = curr.next

        i = length - n + 1
        print(length)
        print(i)
        curr = head
        while curr:
            if i==1:
                # temp = curr.next
                if curr.next:
                    if prev:
                        prev.next = curr.next
                    else:
                        head = curr.next
                else:
                    if prev:
                        prev.next = None
                    else:
                        return None
                # if prev:
                #     # return None
                #     if curr.next:
                #         prev.next = curr.next
                        
                #     else:
                #         prev.next = None
                # else:
                #     if curr.next:
                #         head = curr.next
                #     else:
                #         return None
                return head
            prev = curr
            curr = curr.next
            i -= 1
                