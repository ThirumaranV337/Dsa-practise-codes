'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def topView(self, root):
        # code here
        if root==None:
            return []
        
        queue=[[root,0]]
        hash_map={}
        while len(queue)!=0:
            new_rem=queue.pop(0)
            if new_rem[0].left:
                queue.append([new_rem[0].left,new_rem[1]-1])
            if new_rem[0].right:
                queue.append([new_rem[0].right,new_rem[1]+1])
            if new_rem[1] not in hash_map:
                hash_map[new_rem[1]]=new_rem[0].data
        hash_map = dict(sorted(hash_map.items()))
        ans=[]
        for key in hash_map:
            ans.append(hash_map[key])
        return ans 
        
                
                
        
        
        
        
        
