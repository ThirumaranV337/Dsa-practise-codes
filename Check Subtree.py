'''Structure of binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def isSubTree(self, root1, root2):
        # code here
        
        r1_str=",".join(self.preOrder(root1))
        r2_str=",".join(self.preOrder(root2))
        
        return f",{r2_str}," in f",{r1_str},"
        
        
    
    
    def preOrder(self, root,res=None):
            if res==None:
                res=[]
            if root==None:
                res.append("N")
                return 
            res.append(str(root.data))
            self.preOrder(root.left,res)
            self.preOrder(root.right,res)
            return res
