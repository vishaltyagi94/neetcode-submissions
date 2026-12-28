# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    # def inorder(self, root: Optional[TreeNode], lists: List) -> List[List[int]]:
    #     if not root:
    #         return lists
        
    #     if root.left:
    #         appendage = 
        

    

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        mp = {}
        res = []
        mp[0] = [root.val]
        queue = deque()
        queue.append((root, 0))
        # res.append(root.val)
        
        while queue:
            node, level = queue.popleft()
            mp[level+1] = mp.get(level+1, [])
            if not node.left and not node.right:
                continue
            if node.left:
                queue.append((node.left, level+1))
                mp[level+1].append(node.left.val)
            if node.right:
                queue.append((node.right, level+1))
                mp[level+1].append(node.right.val)

        for level in mp:
            if mp[level]:
                res.append(mp[level]) 
        
        return res


            
        










        # stack = deque([root])
        # lists = [[root.val]]
        # level = newlevel = 0
        # while stack:
        #     node = stack.popleft()
        #     if not newlevel:
        #         tmp = []
        #         newlevel = level + 1
        #         level = newlevel

        #     if node.left:
        #         tmp.append(node.left.val)
        #         stack.append(node.left)
        #     if node.right:
        #         tmp.append(node.right.val)
        #         stack.append(node.right)
        #     if not node.left and not node.right:
        #         tmp = []
        #     newlevel -= 1
        #     print("Node=",node.val)
        #     print("tmp=",tmp)
        #     print("lists=",lists)
        #     print(newlevel)
        #     if tmp and tmp[-1] != tmp:
        #         lists.append(tmp)
        #         print("newList=", lists)
        
        # return lists
            

        