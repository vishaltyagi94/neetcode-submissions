class Node:

    def __init__(self, key: int, val: int) -> None:
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        
        self.cap = capacity
        self.lookup = {}
        self.left = self.right = Node(0,0)
        # Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left
    

    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
    

    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.next, node.prev = nxt, prev


    def get(self, key: int) -> int:
        
        if key in self.lookup:
            self.remove(self.lookup[key])
            self.insert(self.lookup[key])
            return self.lookup[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.lookup:
            self.remove(self.lookup[key])
        self.lookup[key] = Node(key, value)
        self.insert(self.lookup[key])

        if len(self.lookup) > self.cap:
            
            lru = self.left.next
            self.remove(lru)
            del self.lookup[lru.key]
            