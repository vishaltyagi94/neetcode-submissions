# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        
        if not root.left and not root.right:
            return root

        newroot = TreeNode(root.val)
        left = right = None
        if root.left:
            newroot.right = self.invertTree(root.left)
            
        if root.right:
            newroot.left = self.invertTree(root.right)
            
        return newroot
        
        
        