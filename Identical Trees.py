'''
class Node:
    def _init_(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def isIdentical(self, r1, r2):
        # code here
        r1_traverse=self.level_order_traversal(r1)
        r2_traverse=self.level_order_traversal(r2)
        for i  in range(len(r1_traverse)):
            if r1_traverse[i]!=r2_traverse[i]:
                return False
        return True
    def level_order_traversal(self,root):
        ans=[]
        queue=[root]
        while queue:
            curr=queue.pop(0)
            if curr.left:
                queue.append(curr.left)
            else:
                ans.append("N")
            if curr.right:
                queue.append(curr.right)
            else:
                ans.append("N")
            ans.append(curr.data)
        return ans 
                
        
        
