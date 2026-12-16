''' Structure of a Binary Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def boundaryTraversal(self, root):
        # code here
        if root ==None:
            return []
        ans=[]
        if not self.is_leaf(root):
           ans.append(root.data)
        ans_after_left_boundry=self.left_boundry(root.left,ans)
        ans_after_leaf_traversal=self.leaf_traversal(root,ans_after_left_boundry)
        ans_after_right_boundary=self.right_boundary(root.right,ans_after_leaf_traversal)
        return ans_after_right_boundary

    def left_boundry(self,root,ans):
        while root:
            if self.is_leaf(root)==False:
                ans.append(root.data)
            if root.left:
                root=root.left
            else:
                root=root.right
        return ans
                
    def leaf_traversal(self,root,ans):
        if root==None:
            return 
        if self.is_leaf(root):
            ans.append(root.data)
        self.leaf_traversal(root.left,ans)
        self.leaf_traversal(root.right,ans)
        return ans 
    def right_boundary(self,root,ans):
        stack=[]
        while root:
            if not self.is_leaf(root):
                stack.append(root.data)
            if root.right:
                root=root.right
            else:
                root=root.left
        for i in range(len(stack)-1,-1,-1):
            ans.append(stack[i])
        return ans
        
    def is_leaf(self, node):
        return node.left is None and node.right is None
    
    
        
                        
                
