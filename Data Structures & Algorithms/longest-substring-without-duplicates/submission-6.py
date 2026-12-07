class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        maxLen = 0
        l = 0
        r = 0
        hashset = {}
        length = 0
        while i < len(s):
            r += 1
            # print(s[r-1])
            # print("i=", i)
            if s[r-1] not in hashset:
                # print("r=",r)
                maxLen = max(r - l, maxLen)
                # print("r-l=", r-l)
                hashset[s[i]] = i

            else:
                # print(hashset[s[l]])
                p = hashset[s[r-1]]
                # print(p)
                while l<=p:
                    # print("L=",l)
                    # print("delete=",s[l])
                    del hashset[s[l]]
                    l += 1
                    # print("L=",l)
                hashset[s[i]] = i
                # print("hash=", hashset)
                
            i += 1
        return maxLen