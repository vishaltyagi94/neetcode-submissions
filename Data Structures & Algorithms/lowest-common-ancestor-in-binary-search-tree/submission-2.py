# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def findNode(self, root, p) -> List:
        path = None
        if not root:
            return None
        if root.val == p.val:
            return [root]
        else:
            path = self.findNode(root.left, p) or self.findNode(root.right, p)
            if path:
                path.append(root)
            return path

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root:
            return None
        node1Path = self.findNode(root, p)
        node2Path = self.findNode(root, q)

        # print(node1Path)
        # print(node2Path)
        l1 = len(node1Path)
        l2 = len(node2Path)
        while l1 and l2:
            node1 = node1Path.pop()
            node2 = node2Path.pop()
            if node1 == node2:
                lca = node2
            l1 -= 1
            l2 -= 1

        
        # print(lca)
        return lca