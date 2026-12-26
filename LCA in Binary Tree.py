''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def lca(self, root, n1, n2):
        # code here
        if root==None or root.data==n1 or root.data==n2:
            return root
        left=self.lca(root.left,n1,n2)
        right=self.lca(root.right,n1,n2)
        if left==None:
            return right
        elif right==None:
            return left
        else:
            return root
        
        
            
            

