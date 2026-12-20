''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None 
'''

class Solution:
    def leftView(self, root: 'Node') -> list:
        # code here
        if not root:
            return []
        queue=[root]
        ans=[]
        while queue:
            if queue[-1].left:
                ans.append(queue[-1].data)
                queue.append(queue[-1].left)
                queue.pop(0)
            elif queue[-1].right:
                ans.append(queue[-1].data)
                queue.append(queue[-1].right)
                queue.pop(0)
            else:
                ans.append(queue[-1].data)
                queue.pop(0)
        return ans
                
                
                
            
            
                
        
