class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False
        m1 = {}
        for i in s1:
            m1[i] = m1.get(i, 0) + 1
        
        
        i = 0
        while i < len(s2):
            if s2[i] in m1:
                l = i
                r = len(s1) + i - 1
                m2 = m1.copy()
                # print(m2)
                # print(l)
                # print(r)
                
                # print(m1)
                while l <= r and r < len(s2):
                    # print(l)
                    # print(r)
                    # print(s2[l])
                    if s2[l] in m2 and m2[s2[l]] > 0:
                        m2[s2[l]] -= 1
                        l += 1
                        if l == r+1:
                            return True
                    else:
                        l = r+1
            # print("Here")
            i += 1
                
        return False
