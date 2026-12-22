class Solution:
    def findMin(self, nums: List[int]) -> int:
        # l, r = 0, len(nums) - 1
        # smallest = 1001
        # while l <= r:
        #     m = (l + r) // 2
        #     smallest = min(smallest, nums[m])
        #     if m:
        #         if nums[m] < nums[m-1]:
        #             return m
        #         elif nums[m] > nums[m-1]:
        #             l = m
        #     else:
        #         if nums[m] < nums[r]:

            
        return min(nums)