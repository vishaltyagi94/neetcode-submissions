class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Brute force
        if len(s) != len(t):
            return False
        hashmap = [0]*26
        for i in range(len(s)):
            a = ord(s[i]) - ord('a')
            b = ord(t[i]) - ord('a')
            hashmap[a] += 1
            hashmap[b] -= 1
        if any(x!=0 for x in hashmap):
            return False
        return True
        # for i in range(len(s)):
        #     hashmap[s[i]] = hashmap[s[i]]+1 if s[i] in hashmap else 1
        #     hashmap[t[i]] = hashmap[t[i]]-1 if t[i] in hashmap else -1  
      
        # for x in hashmap:
        #     if hashmap[x]!=0 :
        #         return False
        # return True