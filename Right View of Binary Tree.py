'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def rightView(self, root):
        # code here
        container=[]
        if root==None:
            return []
        
        def re_preorder(root,level):
            if not root:
                return 
            if level==len(container):
                container.append(root.data)
            re_preorder(root.right,level+1)
            re_preorder(root.left,level+1)
            return container
        ans=re_preorder(root,0)
        return ans 
