"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]': 
        hashmap = {}
        curr = head
        if not head:
            return None
        newhead = temp = Node(curr.val)
        while curr:
            hashmap[curr] = (curr.next, curr.random, temp)
            curr = curr.next
            if curr:
                temp = Node(curr.val)
        
        for current in hashmap:
            nextnode = hashmap[current][0]
            randomnode = hashmap[current][1]
            tempnode = hashmap[current][2]
            if nextnode:
                tempnode.next = hashmap[nextnode][2]
            if randomnode:
                tempnode.random = hashmap[randomnode][2]

            # if hashmap[current][1]:
            #     print(hashmap[current][1].val)
            # print(hashmap[current][1])
            # # print(hashmap[hashmap[current][1]])
            # hashmap[current][2].next = hashmap[hashmap[current][0]][2]
            # print(hashmap[current][1] in hashmap)
            # hashmap[current][2].random = hashmap[hashmap[current][1]][2] if hashmap[current][1] else None
            
                # if curr.random in hashmap:
                #     temp.random = hashmap[curr.random][2]
                # hashmap[temp]
        return newhead