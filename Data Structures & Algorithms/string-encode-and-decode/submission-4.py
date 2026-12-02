class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = ""
        separator = "#"
        for s in strs:
            l = len(s)
            ret += str(l)+separator+s
        return ret
        

    def decode(self, s: str) -> List[str]:
        words = []
        while s != "":
            num_idx = s.find("#")
            # print("num_idx",num_idx)
            num = s[:num_idx]
            # print("num", num)
            # if not num:
            #     return words
            num = int(num)
            s = s[num_idx+1:]
            # print(s)
            words.append(s[:num])
            # print(words)
            s = s[num:]
        return words
        
             



        # # print(s)
        # words = s.split("|")
        # items = []
        # res = []
        # for word in words:
        #     items.append(word.split("#"))
        # for i, item in enumerate(items):
        #     # print(item)
        #     res.append(item[1])
        # return res
        # num = []
        # num_str=""
        # lit = ""
        # i=0
        # while s != None:
        #     lit = s[i]
        #     if lit != "#":
        #         num_str += i
        #         new_str = s[i+1]
        #     else:
        #         num.append(int(num_str))
        #         new_str = 0