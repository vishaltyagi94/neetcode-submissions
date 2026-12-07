class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        maxLen = 0
        l = 0
        r = 0
        hashset = {}
        length = 0
        while r < len(s):
            r += 1
            if s[r-1] not in hashset:
                maxLen = max(r - l, maxLen)
                hashset[s[r-1]] = r-1

            else:
                p = hashset[s[r-1]]
                while l<=p:
                    del hashset[s[l]]
                    l += 1
                hashset[s[r-1]] = r-1
                
            # i += 1
        return maxLen