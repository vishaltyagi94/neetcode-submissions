# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   

    def isEquivalent(self, root, subRoot):
        
        if not root and not subRoot:
            return True
        
        if root and subRoot and root.val == subRoot.val:
            # print("EQ Root=",root.val)
            # print("EQ Sub=",subRoot.val)
            return self.isEquivalent(root.left, subRoot.left) and self.isEquivalent(root.right, subRoot.right)
            
        else:
            # print("EQ Root=",root.val)
            # print("EQ Sub=",subRoot.val)
            return False


    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        if root and subRoot:
            # print("Root=",root.val)
            # print("Sub=",subRoot.val)
            if self.isEquivalent(root, subRoot):
                return True
            else:
                return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        
        return False