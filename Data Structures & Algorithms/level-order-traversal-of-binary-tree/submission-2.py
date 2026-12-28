# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        
        res = []
        queue = deque()
        queue.append(root)

        while queue:
            queueLen = len(queue)
            level = []

            for i in range(queueLen):
                node = queue.popleft()
                if node:
                    level.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
            
            if level:
                res.append(level)
        
        return res






        # res.append(root.val)
        
        # while queue:
        #     node, level = queue.popleft()
        #     mp[level+1] = mp.get(level+1, [])
        #     if not node.left and not node.right:
        #         continue
        #     if node.left:
        #         queue.append((node.left, level+1))
        #         mp[level+1].append(node.left.val)
        #     if node.right:
        #         queue.append((node.right, level+1))
        #         mp[level+1].append(node.right.val)

        # for level in mp:
        #     if mp[level]:
        #         res.append(mp[level]) 
        
        # return res