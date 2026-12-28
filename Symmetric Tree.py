''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''
from collections import deque

class Solution:
    def isSymmetric(self, root):
        # code here
        if not root:
            return True
        ##left level order traversal
        left_ans=[]
        left_trav_queue=deque([root.left])
        while left_trav_queue:
            curr=left_trav_queue.popleft()
            if curr==None:
                left_ans.append(None)
                continue
            if curr.left:
                left_trav_queue.append(curr.left)
            else:
                left_trav_queue.append(curr.left)
            if curr.right:
                left_trav_queue.append(curr.right)
            else:
                left_trav_queue.append(curr.right)
            left_ans.append(curr.data)
        
        right_ans=[]
        right_trav_queue=deque([root.right])
        while right_trav_queue:
            curr=right_trav_queue.popleft()
            if curr==None:
                right_ans.append(None)
                continue
            if curr.right:
                right_trav_queue.append(curr.right)
            else:
                right_trav_queue.append(curr.right)
            
            if curr.left:
                right_trav_queue.append(curr.left)
            else:
                right_trav_queue.append(curr.left)
            
            right_ans.append(curr.data)
            
        if  left_ans==right_ans:
            return True
        else:
            return False
            
                
                
                
                
            
                
            
                
                
                
                
            
                
                
                
                
                
                
                
            
            
        
