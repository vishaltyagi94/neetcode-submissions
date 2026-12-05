class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while r > l and not self.alphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l, r = l + 1, r - 1
        return True

    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))
# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         p = s.lower()
#         p = list(filter(lambda x: x.isalnum(), p))
#         print(p)
#         l = len(p)
#         i = len(p) // 2
#         for j in range(i):
#             if p[j] != p[l-1-j]:
#                 # print(p[j])
#                 # print(p[l-j])
#                 return False
#         return True
#         # j = len(p) - 1
#         # print(p)
#         # while i <= j:
#         #     if not p[i].isalnum():
#         #         i += 1
#         #         continue
#         #     if not p[j].isalnum():
#         #         j -= 1
#         #         continue
#         #     if p[i] == p[j]:
#         #         i += 1
#         #         j -= 1
#         #     else:
#         #         # print(s[i], s[j])
#         #         return False
#         # return True

