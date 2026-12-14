''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
from collections import deque

class Solution:
    def levelOrder(self, root,res=None):
        # code here
        queue=[]
        ans=[]
        if root!=None:
            queue.append(root)
        queue=deque(queue)
        while len(queue)!=0:
            current_node=queue.popleft()
            
            if current_node.left!=None:
                queue.append(current_node.left)
            if current_node.right!=None:
                queue.append(current_node.right)
            ans.append(current_node.data)
            
        return ans
                
                
            
