''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def postOrder(self, root,res=None):
        if res==None:
            res=[]
        if root==None:
            
            return
        self.postOrder(root.left,res)
        
        self.postOrder(root.right,res)
        res.append(root.data)
        
        return res
        
       
        
        
