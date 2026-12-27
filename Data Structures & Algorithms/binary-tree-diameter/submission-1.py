# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        self.res = 0

        def depth(root):
            if not root:
                return 0
            
            left = depth(root.left)
            right = depth(root.right)
            self.res = max(self.res, left+right)
            return 1 + max(left, right)

        
        depth(root)
        return self.res


       

        


        # while stack:
        #     maxleftdepth = 0
        #     maxrightdepth = 0
        #     node, length = stack.pop()
        #     if root.left:
        #         stack.append((root.left, length + 1))
        #         maxleftdepth = length + 1
        #         print("left=",maxleftdepth)
        #         print("left_Val=",root.left.val)
        #     if root.right:
        #         stack.append((root.right, length + 1))
        #         maxrightdepth = length + 1
        #         print("right=",maxrightdepth)
        #         print("right_Val=",root.right.val)

        # return maxleftdepth + maxrightdepth
