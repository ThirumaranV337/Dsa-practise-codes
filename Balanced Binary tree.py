''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def isBalanced(self, root):
        # code here
        ##counting left
        if root==None:
            return True
        left_height=self.height(root.left)
        right_height=self.height(root.right)
        if abs(left_height - right_height) >1:
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)
            
        
    def height(self,root):
        if root==None:
            return -1
        left_height=self.height(root.left)
        right_height=self.height(root.right)
        return 1+max(left_height,right_height)
        
