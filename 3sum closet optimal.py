class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:


        hash_map={}##we store the sum:difference
        nums.sort()

        for j in range(len(nums)):
            temp_target=target-nums[j]
            left=j+1
            right=len(nums)-1
            while left <right:
                if nums[left]+nums[right]==temp_target:
                    return target
                elif nums[left]+nums[right]>temp_target:
                    hash_map[nums[left]+nums[right]+nums[j]]=abs(nums[left]+nums[right]+nums[j]-target)
                    right-=1
                else:
                    hash_map[nums[left]+nums[right]+nums[j]]=abs(nums[left]+nums[right]+nums[j]-target)
                    left+=1
        less_diff=float("inf")
        closet_sum=0
        for i in hash_map:
            if hash_map[i]<less_diff:
                less_diff=hash_map[i]
                closet_sum=i

        return closet_sum

o1=Solution()
ans=o1.threeSumClosest([-1,2,1,-4],1)


                


        
