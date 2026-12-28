# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(root, high):
            
            count = 0
            if not root:
                return count
            
            high = max(high, root.val)
            count = 1 if root.val >= high else 0
            count = dfs(root.left, high) + dfs(root.right, high) + count
            

            return count
            
        
        return dfs(root, root.val)