class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        ##constructing the frequency
        max_len=0
        left=0
        frequency_tracker={}
        for right in range(len(fruits)):
            if fruits[right] not in frequency_tracker:
                frequency_tracker[fruits[right]]=1
            else:
                frequency_tracker[fruits[right]]+=1
            if len(frequency_tracker)>2:
                while len(frequency_tracker)>2:
                    frequency_tracker[fruits[left]]-=1
                    if frequency_tracker[fruits[left]]==0:
                        frequency_tracker.pop(fruits[left],None)
                    left+=1
            new_len=right-left+1
            max_len=max(new_len,max_len)
        return max_len


      
o1=Solution()
ans=o1.totalFruit([3,3,3,1,2,1,1,2,3,3,4])
