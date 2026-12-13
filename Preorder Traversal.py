
class Node:
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None
class Solution:
    def preOrder(self, root,res=None):
        if res==None:
            res=[]
        if root==None:
            return 
        res.append(root.data)
        self.preOrder(root.left,res)
        self.preOrder(root.right,res)
        return res
        

        

    
