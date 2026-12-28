# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        res = []
        mp = {}
        if not root:
            return []
        queue = deque([root])
        level = 0
        while queue:
            lenQ = len(queue)
            # print("length=",lenQ)
            for i in range(lenQ):
                # print("Here")
                node = queue.popleft()
                
                mp[level] = mp.get(level, [])
                mp[level].append(node.val)
                # print("node=",node.val)
                if node.left:
                    mp[level+1] = mp.get(level+1, [])
                    mp[level+1].append(node.left.val)
                    # print("Map l+1=",mp[level+1])
                    queue.append(node.left)
                    # print(node.left.val)
                    
                if node.right:
                    mp[level+1] = mp.get(level+1, [])
                    mp[level+1].append(node.right.val)
                    queue.append(node.right)
                    
            #         print(node.right.val)
            #         print(mp.get(level+1, []))
            # print(mp[level])
            res.append(mp[level][-1])
            level += 1
        
        return res
            