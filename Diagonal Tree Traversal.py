''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def diagonal(self, root):
        # code here
        queue=[root]
        ans=[]
        while queue:
            curr=queue.pop(0)
            while curr:
                ans.append(curr.data)
                if curr.left!=None:
                    queue.append(curr.left)
                if curr.right!=None:
                    curr=curr.right
                else:
                    break 
        return ans 
            
            
