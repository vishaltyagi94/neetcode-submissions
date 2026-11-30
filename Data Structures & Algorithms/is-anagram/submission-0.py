class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Brute force
        if len(s) != len(t):
            return False
        hashmap = {}
        for i in range(len(s)):
            hashmap[s[i]] = hashmap[s[i]]+1 if s[i] in hashmap else 1
            hashmap[t[i]] = hashmap[t[i]]-1 if t[i] in hashmap else -1  
      
        for x in hashmap:
            if hashmap[x]!=0 :
                return False
        return True