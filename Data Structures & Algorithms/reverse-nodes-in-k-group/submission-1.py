# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        count = 0
        dummy = ListNode()
        start = end = head
        lists = []
        prev = None
        while end:
            lists.append(end)
            # print(end.val)
            if len(lists) == k:
                count += 1
                temp = end.next
                
                if prev:
                    prev.next = end
                
                end = lists.pop()
                
                
                if count == 1:
                    start = end

                while lists:
                    end.next = lists.pop()
                    end = end.next
                end.next = temp
                prev = end
                
            
            end = end.next

        return start