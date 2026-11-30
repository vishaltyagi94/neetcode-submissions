class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmaps = {}

        for x in strs:
            key = "".join(sorted(x))
            # print(x)
            # print(key)
            if key in hashmaps:
                # print(x)
                hashmaps[key].append(x)
            else:
                hashmaps[key] = [x]
        return list(hashmaps[val] for val in hashmaps)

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
                    