class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frequency={}
        for char in s:
            if char not in frequency:
                frequency[char]=0
        window=""
        longest_subarray=float("-inf")
        left=0
        for right in range(len(s)):
            window+=s[right]
            frequency[s[right]]+=1
            while left<right and self.possible(window,frequency)>k:

                frequency[s[left]]-=1

                left+=1
                window=window[1:]
            
            new_len=len(window)
            longest_subarray=max(new_len,longest_subarray)
        return longest_subarray
    def possible(self,window,frequency):
        max_frequent=float("-inf")
        for i in frequency:
            max_frequent=max(max_frequent,frequency[i])
        possible=len(window)-max_frequent
        return possible

o1=Solution()
ans=o1.characterReplacement("AABABBA", k = 1)
