class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        count=0
        for j in range(len(nums)):
            ##finding i
            i_value=None
            for i in range(j-1,-1,-1):
                if nums[j]-nums[i]==diff:
                    i_value=i
            ##finding the k
            k_value=None
            for k in range(j+1,len(nums)):
                if nums[k]-nums[j]==diff:
                    k_value=k
            if i_value!=None and k_value!=None:
                count+=1
        return count
o1=Solution()
ans=o1.arithmeticTriplets([0,1,4,6,7,10],3)   

                

        
