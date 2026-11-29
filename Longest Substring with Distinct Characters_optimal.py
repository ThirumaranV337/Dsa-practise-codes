class Solution:
    def longestUniqueSubstr(self, s):
        # code here
        """Setting the frequency storer"""
        
        max_size=0
        temp_window=""
        i=0
        for j in range(len(s)):
            temp_window+=s[j]
            
            
            while i<=j and not  self.contains(temp_window):
                
                temp_window=temp_window[1:]
                
                i+=1
            if len(temp_window)>max_size:
                max_size=len(temp_window)
        return max_size           
    def contains(self,temp_window):
        hash_s=set(temp_window)
        if len(hash_s)==len(temp_window):
            return True
        return False
            

o1=Solution()
ans=o1.longestUniqueSubstr("geeksforgeeks")







