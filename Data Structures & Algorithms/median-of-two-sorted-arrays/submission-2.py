class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = nums1 + nums2
        nums.sort()
        m = (len(nums)-1) // 2
        if len(nums) % 2 == 0:
            return (nums[m]+nums[m+1]) / 2
        else:
            return nums[m]