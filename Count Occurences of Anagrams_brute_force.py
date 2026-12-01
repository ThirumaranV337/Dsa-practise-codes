class Solution:

    def search(self, pat, txt):
        # code here
        window = ""
        count = 0
        for i in range(len(pat)):
            window += txt[i]
        if pat==window:
            count=1

        for j in range(len(pat), len(txt)):
            window = window[1:]
            window += txt[j]
            if self.contains(window, pat):
                count += 1
        return count

    def contains(self, window, pat):
        temp = window
        for i in pat:
            if i in temp:
                temp.replace(i, "", 1)
            else:
                return False
        return True


o1 = Solution()
ans = o1.search("for", "forxxorfxdofr")
