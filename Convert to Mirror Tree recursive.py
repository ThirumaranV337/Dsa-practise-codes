''' Structure of Binary Tree Node
class Node:
    def _init_(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def mirror(self, root):
        # code here
       if root==None:
           return None
       left=self.mirror(root.left)
       right=self.mirror(root.right)
       root.left=right
       root.right=left
       return root
    
       
