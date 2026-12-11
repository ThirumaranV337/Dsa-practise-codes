class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        min_sum=float("inf")
        for j in range(len(nums)):
            i_value=None
            for i in range(j-1,-1,-1):
                if nums[i]<nums[j]:
                    if i_value==None:
                       i_value=i
                    else:
                        if nums[i_value]>nums[i]:
                            i_value=i
            k_value=None
            for k in range(j+1,len(nums)):
                if nums[k]<nums[j]:
                    if k_value==None:
                       k_value=k
                    else:
                        if nums[k_value]>nums[k]:
                            k_value=k
                    
            if i_value!=None and k_value!=None:
                new_value=nums[i_value]+nums[j]+nums[k_value]
                min_sum=min(min_sum,new_value)
        if min_sum==float("inf"):
            return -1
        else:
            return min_sum
o1=Solution()
ans=o1.minimumSum([5,4,8,7,10,2])
