class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums)+1)]
        for i in nums:
            count[i] = count.get(i,0)+1
        for i, cnt in count.items():
            freq[cnt].append(i)
        returned = []
        for l in range(len(freq)-1, 0, -1):
            for num in freq[l]:
                returned.append(num)
                if len(returned) == k:
                    return returned
        # k_dict = defaultdict(int)
        # for i in nums:
        #     k_dict[i] += 1
        # # print(k_dict)
        # k_items = list(map(lambda item: item[0], sorted(k_dict.items(), key=lambda x: x[1], reverse=True)))
        # # print(k_items)
        # return k_items[:k]
        