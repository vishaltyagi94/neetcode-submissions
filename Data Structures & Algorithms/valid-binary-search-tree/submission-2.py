# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        low = float("infinity")
        high = float("-infinity")
        queue = deque([(root, low, high)])
        while queue:
            lenQ = len(queue)
            for i in range(lenQ):
                node, lowerB, upperB = queue.popleft()
                
                if not node:
                    continue
                # print(node.val)
                # print(lowerB, upperB)
                if node.val >= lowerB or node.val <= upperB:
                    return False
                else:
                    queue.append((node.left, max(upperB, node.val), upperB))
                    queue.append((node.right, lowerB, min(lowerB, node.val)))

            # low = min(node.val, low)
            # high = max(node.val, high)

        
        return True
            
                