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
        ans=[]
        queue=[root]
        while queue:
            curr=queue.pop(0)
            curr.left,curr.right=curr.right,curr.left
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
            ans.append(curr.data)
        return ans 
           
