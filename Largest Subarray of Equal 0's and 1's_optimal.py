class Solution:
    def maxLen(self, arr):
        # code here
        for i in range(len(arr)):
            if arr[i]==0:
                arr[i]=-1

        sum_position={0:-1}
        sum_arr=[]
        max_length=0
        curr_sum=0
        for j in range(len(arr)):
            curr_sum+=arr[j]
            sum_arr.append(curr_sum)
            if curr_sum in  sum_position:
                new_length=len(sum_arr)-sum_position[curr_sum]-1
                if new_length>max_length:
                   max_length=new_length
            else:
                sum_position[curr_sum]=len(sum_arr)-1
        return max_length


o1=Solution()
ans=o1.maxLen([0, 1, 0, 0, 1, 1, 1, 1, 1, 1])
