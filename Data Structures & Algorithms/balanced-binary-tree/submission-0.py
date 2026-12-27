# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    balance = True
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        height = self.height(root)
        return self.balance

        # left = self.isBalanced(root.left)
        # right = self.isBalanced(root.right)
    
    def height(self, root) -> int:
        if not root:
            return 0
        if self.balance:
            left = self.height(root.left)
            right = self.height(root.right)
            if abs(left - right) > 1:
                self.balance = False
            return max(left, right) + 1
        else:
            return False
        
        

        