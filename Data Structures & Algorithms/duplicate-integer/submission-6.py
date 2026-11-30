class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(set(nums)) < len(nums):
            return True
        return False
        # hashmap = {}
        # duplicate = lambda x,y: True if x in y else False
        # for i in nums:
        #     val = duplicate(i, hashmap)
        #     print(val)
        #     hashmap[i] = 1
        #     if val:
        #         return val
        # return False 