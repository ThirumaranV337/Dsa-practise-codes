class Solution:

    def search(self, pat, txt):
        # code here
        count_curr=0
        count_pat={}
        count_win={}
        for i in pat:
            if i in count_pat:
                count_pat[i]+=1
            else:
                count_pat[i]=1
        for j in range(len(pat)):
            if txt[j] in count_win:
                count_win[txt[j]]+=1
            else:
                count_win[txt[j]]=1

        if self.contains(count_win,count_pat):
            count_curr+=1
        for k in range(len(pat),len(txt)):
            if txt[k] in count_win:
                count_win[txt[k]]+=1
            else:
                count_win[txt[k]]=1
            count_win[txt[k-len(pat)]]-=1
            if self.contains(count_win,count_pat):
                count_curr+=1
        return count_curr

    def contains(self, window, pat):
        for i in pat:
            if i not in window or  pat[i] !=window[i]:
                return False
        return True


o1 = Solution()
ans = o1.search("for", "forxxorfxdofr")
