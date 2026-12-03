class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        zero_count=0
        max_len=0
        i=0
        for j in range(len(nums)):
            if nums[j]==0:##checking the current data is zero if yes then increse the zero count 
                zero_count+=1
            while zero_count>k:##checking the incresed zer is correct or not if not then remove the lastly used zero  
                if nums[i]==0:##checking from the last point  if it zero then reduct he i
                    zero_count-=1
                i+=1##then moving the i need to move even it is zero oe else 1 
            curr_len=j-i+1##calculating the new curr length
            max_len=max(curr_len,max_len)##finding the new max
        return max_len


            







                    




        
