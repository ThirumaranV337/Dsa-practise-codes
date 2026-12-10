class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        count=0
        for i in range(len(nums)):
            window=[]
            for j in range(i,len(nums)):
                window.append(nums[j])
                if len(set(window))==k:
                    count+=1
        return count
                


        
        
