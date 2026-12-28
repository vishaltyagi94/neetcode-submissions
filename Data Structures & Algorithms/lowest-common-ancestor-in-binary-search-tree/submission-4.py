# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # def search(self, root: TreeNode, node: TreeNode):
    #     if not root:
    #         return None
    #     path = None
    #     if root.val > node.val:
    #         path = self.search(root.right)
    #     else:
    #         path =self.search(root.left)
        


    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        if not root:
            return None
        
        while True:
            # print("root=",root.val)
            # print("p=",p.val)
            # print("q=",q.val)
            
            if (root.val >= p.val and root.val <= q.val) or (root.val <= p.val and root.val >= q.val):
                return root
            elif root.val < p.val and root.val < q.val:
                return self.lowestCommonAncestor(root.right, p, q)
            else:
                return self.lowestCommonAncestor(root.left, p, q)
