''' Structure of binary tree Node 
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def diameter(self, root):
        # code here
        self.diameter=0
        self.height(root)
        return self.diameter
    def height(self,root):
        if root==None:
            return 0
        left_height=self.height(root.left)
        right_height=self.height(root.right)
        self.diameter=max(self.diameter,left_height+right_height)
        return 1+max(left_height,right_height)
        
        
