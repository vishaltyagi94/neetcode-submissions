# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        res = []

        def dfs(root, depth):
            if not root:
                return None
            
            if len(res) <= depth:
                if root.right:
                    
                    res.append(root.right.val)
            dfs(root.right, depth+1)
            
            # print(res)
            # print(depth)
            # print(len(res))
            # print("node=",root.val)

            if len(res) <= depth:
                if root.left:
                    
                    res.append(root.left.val)
            dfs(root.left, depth+1)

        if not root:
            return []
        res.append(root.val)
        dfs(root, 1)
        return res

        

            