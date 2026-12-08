class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        left=0
        middle=0
        odd_count=0
        sub_count=0
        for right in range(len(nums)):
            if nums[right]%2!=0:
                odd_count+=1
            while odd_count>k:
                if nums[left]%2!=0:
                    odd_count-=1
                left+=1
                middle=left


            if odd_count==k:
                while nums[middle]%2==0:
                    middle+=1
                sub_count+=middle-left+1
        return sub_count
o1=Solution()
ans=o1.numberOfSubarrays([91473,45388,24720,35841,29648,77363,86290,58032,53752,87188,34428,85343,19801,73201],4)




       
