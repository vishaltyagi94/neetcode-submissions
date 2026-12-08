class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = {}
        l = 0
        length = 0
        # r= 0
        maxF = 0
        for r in range(len(s)):
            mp[s[r]] = 1 + mp.get(s[r], 0)
            maxF = max(maxF, mp[s[r]])
            while r - l + 1 - maxF > k:
                mp[s[l]] -= 1
                l += 1
            
            length = max(length, r-l+1)



        # for i in range(len(s)):
        #     count, maxl = {}, 0
        #     for j in range(i, len(s)):
        #         count[s[j]] = 1 + count.get(s[j], 0)
        #         maxl = max(maxl, count[s[j]])
                
        #         if (j - i + 1) - maxl <= k:
        #             length = max(length, j-i+1)
                
        # while r < len(s):
        #     if s[r] == s[l]:
        #         mp[s[r]] = r
        #         length = max(length, r-l+1)
        #     else:
        #         mp[s[r]] = r
        #         l = min(l+k, mp[s[l]])
        #     r += 1

        return length


            
