class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        count_nice=0
        for i in range(len(nums)):
            sub_array=[]
            for j in range(i,len(nums)):
                sub_array.append(nums[j])
                if self.count_k(sub_array)==k:
                    count_nice+=1
                elif self.count_k(sub_array)>k: 
                    break
        return count_nice
    def count_k(self,arr):
        count=0
        for i in arr:
            if i%2!=0:
                count+=1
        return count



        
