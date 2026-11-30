class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) < len(nums)
        # hashmap = {}
        # duplicate = lambda x,y: True if x in y else False
        # for i in nums:
        #     val = duplicate(i, hashmap)
        #     print(val)
        #     hashmap[i] = 1
        #     if val:
        #         return val
        # return False 