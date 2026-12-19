# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:

        nodes=[]
        def dfs(root,row,col):
            if not root:
                return 
            nodes.append((col,row,root.val))
            dfs(root.left,row+1,col-1)
            dfs(root.right,row+1,col+1)
        dfs(root,0,0)
        nodes.sort()
        ans=[]
        prev=float("-inf")
        for col,row,node in nodes:
            if col!=prev:
                ans.append([])
                prev=col
                
            ans[-1].append(node)
            
        return ans
        
