class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmaps = defaultdict(list)
        for x in strs:
            count = [0]*26
            for i in x:
                count[ord(i) - ord('a')] += 1
            hashmaps[tuple(count)].append(x)
        return list(hashmaps.values())
    # def createAnagramHashmap(self, s):
    #     hashtable = [0]*26
    #     for i in s:
    #         hashtable[ord(i) - ord('a')] += 1
    #     return tuple(hashtable)


    # def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    #     hashmaps = {}
        

    #     for x in strs:
    #         tempKey = self.createAnagramHashmap(x)
    #         if tempKey in hashmaps:
    #             hashmaps[tempKey].append(x)
    #         else:
    #             hashmaps[tempKey] = [x]
    #     return list(hashmaps.values())



# Time limit exceeded

        # sorted_strs = list("".join(sorted(x)) for x in strs)
        # # print(sorted_strs)
        # output_strs = []
        # visited = {}
        # for x in range(len(strs)):
        #     if strs[x] in visited:
        #         continue
        #     temps = [strs[x]]
        #     # print(temps)
        #     visited[strs[x]] = 1
        #     # print("Visited - ", visited)
        #     for y in range(x+1, len(strs)):
        #         if strs[y] in visited:
        #             continue
        #         if sorted_strs[x] == sorted_strs[y]:
        #             temps.append(strs[y])
        #             # print("Temps - ", temps)
        #             visited[strs[y]] = 1
        #     output_strs.append(temps)
        # return output_strs 
                    