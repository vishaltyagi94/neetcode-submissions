# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxSum = float("-inf")

        def dfs(node, localSum):
            if not node:
                return 0
            
            
            leftSum = max(0, dfs(node.left, localSum))
            rightSum = max(0, dfs(node.right, localSum))
            localSum = node.val + leftSum + rightSum
            self.maxSum = max(self.maxSum, localSum)

            return node.val + max(leftSum, rightSum)
            

        dfs(root, root.val)
        return self.maxSum