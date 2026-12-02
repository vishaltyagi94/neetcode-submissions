class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_dict = defaultdict(int)
        for i in nums:
            k_dict[i] += 1
        # print(k_dict)
        k_items = list(map(lambda item: item[0], sorted(k_dict.items(), key=lambda x: x[1], reverse=True)))
        # print(k_items)
        return k_items[:k]
        