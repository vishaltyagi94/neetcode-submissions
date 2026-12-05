class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        p = s.lower()
        while i <= j:
            if not p[i].isalnum():
                i += 1
                continue
            if not p[j].isalnum():
                j -= 1
                continue
            if p[i] == p[j]:
                i += 1
                j -= 1
            else:
                # print(s[i], s[j])
                return False
        return True

