# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        in_map = {None: None}

        for i, key in enumerate(inorder):
            in_map[key] = i
        
        self.pre_idx = 0
        
        return self.divide(0, len(inorder) - 1, preorder, inorder, in_map)

        
    
    def divide(self, l, r, preorder, inorder, nodemap):
        
        if l > r:
            return None
        
        root_val = preorder[self.pre_idx]
        self.pre_idx += 1
        root = TreeNode(root_val)

        mid = nodemap[root_val]
        root.left = self.divide(l, mid -1, preorder, inorder, nodemap)
        root.right = self.divide(mid + 1, r, preorder, inorder, nodemap)
        return root

        # root_idx = nodemap[root.val]
        # left = inorder[:root_idx]
        # right = inorder[root_idx+1:]
        
        # print("left=",left)
        # print("right=",right)

        # if len(left) > 1:
        #     root.left = self.divide(l, r, preorder, left, nodemap)
        #     print("len>1 LEFT=",root.left.val)
        # elif left:
        #     root.left = TreeNode(left[0])
        #     print("LEFT=",root.left.val)
        # else:
        #     root.left = None
        #     print("LEFT NULL")
        # if len(right) > 1:
        #     root.right = self.divide(l, r, preorder, right, nodemap)
        #     print("len>1 RIGHT=",root.right.val)
        # elif right:
        #     root.right = TreeNode(right[0])
        #     print("RIGHT=",root.right.val)
        # else:
        #     root.right = None
        #     print("RIGHT NULL")
        
        # print(root.val)
        # return root