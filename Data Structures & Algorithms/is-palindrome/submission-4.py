class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]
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

