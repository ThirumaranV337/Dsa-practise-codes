class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        ##constructing the frequency
        max_len=0
        for i in range(len(fruits)):
            basket_maintainer=set()
            for j in range(i,len(fruits)):
                basket_maintainer.add(fruits[j])
                if len(basket_maintainer)<=2:
                    max_len=max(max_len,j-i+1)  
                else:
                    break
        return max_len


o1=Solution()
ans=o1.totalFruit([3,3,3,1,2,1,1,2,3,3,4])
