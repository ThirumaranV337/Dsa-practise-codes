class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        three_sum_store=set()
       
        nums.sort()
        for i in range(len(nums)):
            left=i+1
            right=len(nums)-1
            target=0-nums[i]
            while left<right:
                if nums[left]+nums[right]==target:
                    three_sum_store.add((nums[i],nums[left],nums[right]))
                   
                    
                    left+=1
                    right-=1
                elif nums[left]+nums[right]<target:
                    left+=1
                else:
                    right-=1
        return [list(tup) for tup in three_sum_store]
o1=Solution()
ans=o1.threeSum([0,0,0]) 





        
