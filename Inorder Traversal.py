
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None


class Solution:
    def inOrder(self, root,res=None):
        if res==None:
            res=[]
        if root==None:
            
            return res
        
        self.inOrder(root.left,res)
        res.append(root.data)
        self.inOrder(root.right,res)
       
        return res
        
