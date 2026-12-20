'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def bottomView(self, root):
        # code here
        queue=[[root,0]]
        vert_map={}
        while queue:
            curr=queue.pop(0)
            if curr[0].left:
                queue.append([curr[0].left,curr[1]-1])
            if curr[0].right:
                queue.append([curr[0].right,curr[1]+1])
            vert_map[curr[1]]=curr[0].data
        vert_map = dict(sorted(vert_map.items()))
        ans=[]
        for val in vert_map:
            ans.append(vert_map[val])
        return ans 
            
        
           
                
