class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l = 0
        r = len(nums) - 1
        while l <= r:
            # print("l=",l)
            # print("r=",r)
            mid = (r + l) // 2
            # print("nums[mid]=",nums[mid])
            
            
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                l = mid + 1
            if nums[mid] > target:
                r = mid - 1
        return -1

        # l = 0
        # r = 5
        # mid = 2
        # num[mid] = 2
        # num < target
        # l = 3

        # l = 3
        # r = 5
        # mid = 2
        # num[mid] = 2
             
